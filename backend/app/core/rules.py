def evaluate_numeric(
    required: float,
    proposed: float,
    field: str
) -> str:

    # Higher is better
    if field in {
        "experience",
        "team_size"
    }:
        return "green" if proposed >= required else "red"

    # Lower is better
    if field in {
        "delivery_period",
        "response_time"
    }:
        return "green" if proposed <= required else "red"

    return "green" if proposed >= required else "red"


def evaluate_text(
    required: str,
    proposed: str
) -> str:

    if required.strip().lower() == proposed.strip().lower():
        return "green"

    return "red"