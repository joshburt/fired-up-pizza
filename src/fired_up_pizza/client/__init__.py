"""Fired Up Pizza client SDK.

Hand-written HTTP client for the Fired Up Pizza REST API.  Provides typed
sub-clients for each API domain (customers, pizzas, orders, loyalty) exposed
through a single ``AppClient`` facade.
"""

from fired_up_pizza.client.client import AppClient

__all__ = ["AppClient"]
