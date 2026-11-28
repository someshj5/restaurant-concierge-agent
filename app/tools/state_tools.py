
from langchain.tools import tool, ToolRuntime
from langchain.messages import ToolMessage
from langgraph.types import Command

from data.restaurants import RESTAURANTS

from app.core.context import RestaurantRuntimeContext
from app.schemas.agent_state import RestaurantAgentState
from app.core.logger import (
    log_tool_start,
    log_tool_success,
)


@tool
def save_customer_preferences(
    *,
    preferred_cuisines: list[str] | None = None,
    preferred_area: str | None = None,
    max_budget: int | None = None,
    dietary_requirements: list[str] | None = None,
    seating_preference: str | None = None,
    runtime: ToolRuntime[
        RestaurantRuntimeContext,
        RestaurantAgentState
    ] = None,
) -> Command:
    """
    Save customer restaurant preferences in the current conversation state.

    Use this when a customer expresses preferences they want the agent
    to use for restaurant recommendations.
    """

    log_tool_start("save_customer_preferences")

    if max_budget is not None and max_budget < 0:
        raise ValueError("Budget cannot be negative.")

    existing = runtime.state.get("customer_preferences", {})

    updates = {
        "preferred_cuisines": preferred_cuisines,
        "preferred_area": preferred_area,
        "max_budget": max_budget,
        "dietary_requirements": dietary_requirements,
        "seating_preference": seating_preference,
    }

    # Preserve existing preferences when a field is not supplied.
    updated_preferences = {
        **existing,
        **{
            key: value
            for key, value in updates.items()
            if value is not None
        },
    }

    log_tool_success("save_customer_preferences")

    return Command(
        update={
            "customer_preferences": updated_preferences,
            "messages": [
                ToolMessage(
                    content=(
                        "Customer preferences saved successfully "
                        f"for the current conversation. "
                        f"Customer ID: {runtime.context.customer_id}"
                    ),
                    tool_call_id=runtime.tool_call_id,
                )
            ],
        }
    )


@tool
def get_customer_preferences(
    runtime: ToolRuntime[
        RestaurantRuntimeContext,
        RestaurantAgentState
    ],
) -> dict:
    """
    Retrieve customer preferences saved in the current conversation.
    Use this when the customer asks what preferences you remember.
    """

    log_tool_start("get_customer_preferences")

    preferences = runtime.state.get(
        "customer_preferences",
        {}
    )

    log_tool_success("get_customer_preferences")

    return preferences


@tool
def select_restaurant(
    restaurant_id: str,
    runtime: ToolRuntime[
        RestaurantRuntimeContext,
        RestaurantAgentState
    ],
) -> Command | str:
    """
    Select a restaurant for the current customer.

    Use this when the customer explicitly chooses a restaurant.
    This does not create a reservation.
    """

    log_tool_start("select_restaurant")

    restaurant = next(
        (
            item
            for item in RESTAURANTS
            if item["id"] == restaurant_id
        ),
        None,
    )

    if restaurant is None:
        return f"Restaurant not found: {restaurant_id}"

    log_tool_success("select_restaurant")

    return Command(
        update={
            "selected_restaurant": restaurant,
            "booking_status": "restaurant_selected",
            "messages": [
                ToolMessage(
                    content=(
                        f"{restaurant['name']} selected successfully. "
                        "No reservation has been created."
                    ),
                    tool_call_id=runtime.tool_call_id,
                )
            ],
        }
    )


@tool
def get_request_context(
    runtime: ToolRuntime[
        RestaurantRuntimeContext,
        RestaurantAgentState
    ],
) -> dict:
    """
    Retrieve application request settings such as locale,
    currency and communication channel.
    """

    log_tool_start("get_request_context")

    context = runtime.context

    result = {
        "channel": context.channel,
        "locale": context.locale,
        "currency": context.currency,
        "session_id": context.session_id,
    }

    log_tool_success("get_request_context")

    return result

@tool
def get_selected_restaurant(
    runtime: ToolRuntime[
        RestaurantRuntimeContext,
        RestaurantAgentState
    ],
) -> dict:
    """
    Retrieve the restaurant selected by the customer
    in the current conversation.
    """

    log_tool_start("get_selected_restaurant")

    restaurant = runtime.state.get("selected_restaurant")

    log_tool_success("get_selected_restaurant")

    if not restaurant:
        return {"message": "No restaurant has been selected yet."}

    return restaurant