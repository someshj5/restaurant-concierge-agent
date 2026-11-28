from typing import Any
from typing_extensions import NotRequired

from langchain.agents import AgentState


class RestaurantAgentState(AgentState):
    """
    Custom short-term state for the restaurant concierge.

    AgentState already provides the messages field.
    We extend it with restaurant-specific fields.
    """

    customer_preferences: NotRequired[dict[str, Any]]

    selected_restaurant: NotRequired[dict[str, Any] | None]

    booking_status: NotRequired[str]