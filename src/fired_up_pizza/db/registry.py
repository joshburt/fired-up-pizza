"""Model registry for Alembic autogenerate.

Importing this module ensures every model is registered on ``Base.metadata``
so that Alembic can detect the full schema.
"""

from fired_up_pizza.db.base import Base
from fired_up_pizza.db.models.customer import Customer  # noqa: F401
from fired_up_pizza.db.models.loyalty import (  # noqa: F401
    LoyaltyAccount,
    LoyaltyTransaction,
)
from fired_up_pizza.db.models.order import Order, OrderItem  # noqa: F401
from fired_up_pizza.db.models.pizza import Pizza  # noqa: F401

__all__ = ["Base"]
