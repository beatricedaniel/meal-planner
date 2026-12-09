"""Agent loop: search → propose a pair → evaluate_plan → swap if needed."""

MAX_STEPS = 8


def plan_meals(request: str) -> dict:
    """Return a lunch + soup plan for the given request."""
    raise NotImplementedError
