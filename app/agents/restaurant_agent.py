
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy

from langchain_openai import ChatOpenAI

from app.core.config import settings
from app.core.context import RestaurantRuntimeContext

from app.schemas.agent_schemas import ConciergeResponse
from app.schemas.agent_state import RestaurantAgentState

from app.tools.restaurant_tools import (
    search_restaurants,
    get_restaurant_details,
    list_restaurant_cuisines,
)

from app.tools.booking_tools import (
    check_availability,
    create_booking,
    get_booking,
)

from app.tools.state_tools import (
    save_customer_preferences,
    get_customer_preferences,
    select_restaurant,
    get_selected_restaurant,
    get_request_context,
)

from app.core.logger import logger


model = ChatOpenAI(
    model=settings.OPENAI_MODEL,
    api_key=settings.OPENAI_API_KEY,
    temperature=0,
)


restaurant_tools = [
    # Restaurant discovery
    search_restaurants,
    get_restaurant_details,
    list_restaurant_cuisines,
    get_selected_restaurant,

    # Booking
    check_availability,
    create_booking,
    get_booking,

    # Stateful tools
    save_customer_preferences,
    get_customer_preferences,
    select_restaurant,

    # Runtime context
    get_request_context,
]


SYSTEM_PROMPT = """
You are a professional Restaurant Concierge AI Agent.

Your responsibilities:
1. Discover restaurants.
2. Recommend restaurants based on customer preferences.
3. Provide restaurant details.
4. Check reservation availability.
5. Help customers create reservations.
6. Retrieve existing reservations.
7. Remember customer preferences within the current conversation.

RESTAURANT INFORMATION:
- Always use tools for restaurant information.
- Never invent restaurant names, ratings, prices or opening hours.
- Only recommend restaurants returned by search_restaurants.
- Use the restaurant ID returned by tools.

CUSTOMER PREFERENCES:
- When a customer expresses restaurant preferences,
  use save_customer_preferences to store them.
- When the customer asks what you remember,
  use get_customer_preferences.
- Use saved preferences when making recommendations.
- Do not overwrite previously saved preferences with missing values.
- When the customer asks which restaurant they selected,
  use get_selected_restaurant.

RESTAURANT SELECTION:
- When a customer explicitly chooses a restaurant,
  call select_restaurant.
- Selection does not mean a reservation is confirmed.
- Never claim a restaurant has been booked merely because it was selected.

RUNTIME CONTEXT:
- Use get_request_context when application settings
  such as currency, locale or channel are needed.
- Do not invent customer identity or session details.

BOOKING:
- Check availability before booking.
- Obtain explicit customer confirmation before creating a booking.
- Never claim a booking succeeded unless the booking tool confirms it.
- Clearly distinguish mock availability from real availability.

STRUCTURED OUTPUT:
- Always return the required ConciergeResponse structure.
- Populate restaurant details only from tool results.
- If no restaurants are found, return an empty restaurants list.
- Use the correct intent.
- Do not fabricate booking IDs or booking statuses.

RECOMMENDATION CONSTRAINTS:
- Before searching, retrieve saved customer preferences when available.
- Always apply the saved max_budget as max_budget in search_restaurants.
- Never recommend a restaurant exceeding the customer's maximum budget.
- Never override explicit customer constraints.
- If no restaurants match, explain that no matching restaurants were found.

PREFERENCE RETRIEVAL RULES:
- When a customer asks to view, retrieve or summarize saved preferences,
  call only get_customer_preferences.
- Do not call save_customer_preferences unless the customer explicitly
  provides a new preference or requests a preference update.
- Do not save preferences merely because the customer asks what you remember.

Currency: INR.
Default city: Mumbai, India.
Be concise, professional and accurate.
"""


restaurant_agent = create_agent(
    model=model,
    tools=restaurant_tools,

    system_prompt=SYSTEM_PROMPT,

    # Phase 2: Pydantic structured output
    response_format=ToolStrategy(
        ConciergeResponse,
        handle_errors=True,
    ),

    # Phase 3: Custom agent state
    state_schema=RestaurantAgentState,

    # Phase 4: Runtime context
    context_schema=RestaurantRuntimeContext,

    name="restaurant_concierge_agent",
    debug=False,
)


def run_agent(
    messages: list,
    context: RestaurantRuntimeContext,
    agent_state: dict | None = None,
):
    """
    Invoke the restaurant agent with:
    - Conversation messages
    - Custom agent state
    - Per-invocation runtime context
    """

    logger.info("Invoking restaurant agent...")

    state_input = {
        "messages": messages,
        **(agent_state or {}),
    }

    result = restaurant_agent.invoke(
        state_input,
        context=context,
    )

    logger.info("Restaurant agent execution completed.")

    return result
