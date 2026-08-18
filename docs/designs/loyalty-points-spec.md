# Design Spec · Loyalty Points

> **Specification, not implementation.** No module described here has been written in this form. The actual codebase has a `LoyaltyService` and `LoyaltyAccount`/`LoyaltyTransaction` models, but they were implemented directly rather than through this spec. See [`README.md` · What Is Real vs Illustrative](../../README.md#what-is-real-vs-illustrative).

**Work package:** [`docs/plans/loyalty-points-system.md`](../plans/loyalty-points-system.md)
**ADR:** [`docs/architecture/loyalty-points-storage.md`](../architecture/loyalty-points-storage.md)
**Designer run:** sling 2 (first rejected for missing edge cases -- see `DECISIONS.md`)
**Generated:** 2026-04-11
**Re-grounded:** 2026-08-17 -- updated to Python/FastAPI/SQLAlchemy stack.

---

## Purpose

Specify the service, repository, and API router modules that together implement Story 1 and Story 2 of the loyalty points work package. The Coder agent consumes this spec directly; every bullet below must be implemented unchanged unless the Reviewer explicitly approves a deviation.

---

## Module 1 -- `src/fired_up_pizza/services/loyalty_service.py`

### Location

`src/fired_up_pizza/services/loyalty_service.py` -- mirrors the pattern of `src/fired_up_pizza/services/order_service.py`. Same class structure: constructor takes repositories, public methods raise domain errors.

### Class

```python
class LoyaltyService:
    def __init__(
        self,
        loyalty_account_repo: LoyaltyAccountRepository,
        loyalty_transaction_repo: LoyaltyTransactionRepository,
    ) -> None: ...

    async def create_account(self, customer_id: int) -> LoyaltyAccount: ...
    async def get_account(self, account_id: int) -> LoyaltyAccount: ...
    async def get_account_by_customer(self, customer_id: int) -> LoyaltyAccount: ...
    async def record_transaction(
        self, account_id: int, order_id: int | None, points_delta: int, reason: str
    ) -> LoyaltyTransaction: ...
```

### Behavior

- `create_account(customer_id)` creates a `LoyaltyAccount` with `points_balance = 0`. Raises `ConflictError` if the customer already has an account.
- `get_account(account_id)` returns the account. Raises `NotFoundError` if missing.
- `get_account_by_customer(customer_id)` returns the account for a customer. Raises `NotFoundError` if missing.
- `record_transaction(account_id, order_id, points_delta, reason)` updates the account's `points_balance` by adding `points_delta`, then inserts a `LoyaltyTransaction` row with the given `reason`.

### Edge cases

| Case | Expected behavior |
|------|-------------------|
| `points_delta` is 0 | Insert a transaction row with `points_delta = 0`. Balance unchanged. Do not raise. |
| `points_delta` would make balance negative | Allow it. The service is a ledger, not a policy enforcer. Redemption policy (cannot spend more than balance) is a future concern. |
| `account_id` does not exist | Raise `NotFoundError`. |
| `customer_id` already has an account | Raise `ConflictError` from `create_account`. |

---

## Module 2 -- `src/fired_up_pizza/db/repositories/loyalty.py`

### Location

`src/fired_up_pizza/db/repositories/loyalty.py` -- mirrors the pattern of `src/fired_up_pizza/db/repositories/order.py`. Extends `BaseRepository[LoyaltyAccount]` and `BaseRepository[LoyaltyTransaction]`.

### Classes

```python
class LoyaltyAccountRepository(BaseRepository[LoyaltyAccount]):
    model = LoyaltyAccount

    async def get_by_customer_id(self, customer_id: int) -> LoyaltyAccount | None: ...

class LoyaltyTransactionRepository(BaseRepository[LoyaltyTransaction]):
    model = LoyaltyTransaction

    async def list_by_account(
        self, loyalty_account_id: int
    ) -> Sequence[LoyaltyTransaction]: ...
```

### Behavior

- `LoyaltyAccountRepository.get_by_customer_id(customer_id)` runs `select(LoyaltyAccount).where(LoyaltyAccount.customer_id == customer_id)` and returns `scalar_one_or_none()`.
- `LoyaltyTransactionRepository.list_by_account(loyalty_account_id)` returns all transactions for a given account, newest first.

---

## Module 3 -- `src/fired_up_pizza/api/routers/loyalty.py`

### Location

`src/fired_up_pizza/api/routers/loyalty.py` -- new file, registered in `src/fired_up_pizza/api/app.py` as `app.include_router(loyalty.router, prefix="/v1")`.

### Endpoints

**`POST /v1/loyalty/accounts`**

Request: `{ "customer_id": 1 }`
Response (201): `LoyaltyAccountRead` schema
Errors: 409 if customer already has an account

**`GET /v1/loyalty/accounts/{account_id}`**

Response: `LoyaltyAccountRead` schema (includes `points_balance` and `transactions`)
Errors: 404 if not found

**`GET /v1/loyalty/by-customer/{customer_id}`**

Response: `LoyaltyAccountRead` schema
Errors: 404 if customer has no account

### Schemas

```python
class LoyaltyAccountCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    customer_id: int

class LoyaltyAccountRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    customer_id: int
    points_balance: int
    transactions: list[LoyaltyTransactionRead]
    created_at: datetime
    updated_at: datetime

class LoyaltyTransactionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    loyalty_account_id: int
    order_id: int | None
    points_delta: int
    reason: str
    created_at: datetime
```

### Wiring

Providers in `src/fired_up_pizza/api/providers.py`:

```python
def get_loyalty_account_repository(session: SessionDep) -> LoyaltyAccountRepository: ...
def get_loyalty_transaction_repository(session: SessionDep) -> LoyaltyTransactionRepository: ...
def get_loyalty_service(
    account_repo: LoyaltyAccountRepoDep,
    txn_repo: LoyaltyTransactionRepoDep,
) -> LoyaltyService: ...
```

---

## Integration with Order Service

### Modification to `src/fired_up_pizza/services/order_service.py`

In `OrderService.create_order()`, after the `Order` is persisted:

```python
points_earned = total_cents // 100
if points_earned > 0:
    account = await self._loyalty_account_repo.get_by_customer_id(customer_id)
    if account is not None:
        account.points_balance += points_earned
        await self._loyalty_account_repo.update(account)
```

### Modification to the cancel path

When an order transitions to `cancelled`, find the customer's loyalty account and record a transaction with `points_delta = -(total_cents // 100)` and `reason = "award_rollback"`. Swallow `NotFoundError` -- it's safe to cancel an order for a customer with no loyalty account.

---

## Data Flow

```
POST /v1/orders
  -> OrderService.create_order()
       -> OrderRepository.add(order)
       -> LoyaltyAccountRepository.get_by_customer_id(customer_id)
       -> account.points_balance += points_earned
       -> LoyaltyAccountRepository.update(account)
       -> return order with points_earned in response

GET /v1/loyalty/accounts/{account_id}
  -> LoyaltyService.get_account(account_id)
       -> LoyaltyAccountRepository.get(account_id)
       -> return LoyaltyAccountRead

GET /v1/loyalty/by-customer/{customer_id}
  -> LoyaltyService.get_account_by_customer(customer_id)
       -> LoyaltyAccountRepository.get_by_customer_id(customer_id)
       -> return LoyaltyAccountRead
```

---

## Test Plan

Tests the Coder must write:

- `tests/unit/test_loyalty_service.py`:
  - `create_account` creates an account with balance 0
  - `create_account` raises `ConflictError` if customer already has one
  - `get_account` raises `NotFoundError` for missing account
  - `record_transaction` updates balance and inserts a transaction row
  - `record_transaction` with negative delta reduces balance
- `tests/integration/test_loyalty_api.py`:
  - `POST /v1/loyalty/accounts` returns 201 with correct schema
  - `GET /v1/loyalty/accounts/{id}` returns the account
  - `GET /v1/loyalty/accounts/{id}` returns 404 for missing account
  - `GET /v1/loyalty/by-customer/{id}` returns the account for that customer

---

## References

- Work package: `docs/plans/loyalty-points-system.md`
- ADR: `docs/architecture/loyalty-points-storage.md`
- Similar existing service: `src/fired_up_pizza/services/order_service.py`
- Similar existing repository: `src/fired_up_pizza/db/repositories/order.py`
- Project manifest: `docs/PROJECT_MANIFEST.md`
