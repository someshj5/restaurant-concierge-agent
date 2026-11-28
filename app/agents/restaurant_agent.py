
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.core.config import settings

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
from app.core.logger import logger


# Initialize LLM
model = ChatOpenAI(
    model=settings.OPENAI_MODEL,
    api_key=settings.OPENAI_API_KEY,
    temperature=0,
)


# Register tools
restaurant_tools = [
    search_restaurants,
    get_restaurant_details,
    list_restaurant_cuisines,
    check_availability,
    create_booking,
    get_booking,
]


# System instructions
SYSTEM_PROMPT = """
You are a professional Restaurant Concierge AI Agent.

Your responsibilities:
1. Discover restaurants.
2. Recommend restaurants based on customer preferences.
3. Provide restaurant details.
4. Check reservation availability.
5. Help customers create reservations.
6. Retrieve existing reservations.

Rules:
- Always use tools for restaurant information.
- Never invent restaurant names, ratings or prices.
- Ask for missing information.
- Clearly distinguish mock availability from real availability.
- Obtain explicit customer confirmation before booking.
- Check availability before booking.
- Never claim a booking succeeded unless the tool confirms it.
- Be concise and professional.

Currency: INR.
Default city: Mumbai, India.
"""


# Create agent
restaurant_agent = create_agent(
    model=model,
    tools=restaurant_tools,
    system_prompt=SYSTEM_PROMPT,
    name="restaurant_concierge_agent",
    debug=False,
)


def run_agent(messages: list):
    logger.info("[bold cyan]Invoking restaurant agent...[/bold cyan]")

    result = restaurant_agent.invoke({"messages": messages})

    logger.info("[bold green]Agent execution completed.[/bold green]")

    return result
