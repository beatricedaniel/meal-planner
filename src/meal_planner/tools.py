"""Tools the agent can call.

- search_recipes: retrieval over the recipe database (RAG).
- get_price: ingredient price lookup.
- evaluate_plan: scales recipes, computes total cost and time, and checks constraints.
"""

from __future__ import annotations


def search_recipes(query: str, filters: dict | None = None, k: int = 10) -> list[dict]:
    """Return up to k recipes matching the query and metadata filters."""
    raise NotImplementedError


def get_price(ingredient: str) -> dict:
    """Return the price per unit for an ingredient, or close matches if not found."""
    raise NotImplementedError


def evaluate_plan(lunch_id: str, soup_id: str, portions: int = 5) -> dict:
    """Return scaled ingredients, total cost, total time and pass/fail per constraint."""
    raise NotImplementedError
