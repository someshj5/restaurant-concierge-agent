
from app.agents.restaurant_agent import run_agent
from app.core.context import RestaurantRuntimeContext

from app.core.logger import (
    console,
    print_agent,
    print_error,
)


def display_structured_response(response):
    """Display the validated Pydantic response."""

    print_agent(response.message)

    if response.restaurants:
        console.print("\n[bold cyan]Restaurant Recommendations[/bold cyan]")

        for index, restaurant in enumerate(response.restaurants, start=1):
            console.print(
                f"\n[bold green]{index}. {restaurant.restaurant_name}[/bold green]"
            )
            console.print(f"   ID: {restaurant.restaurant_id}")
            console.print(f"   Area: {restaurant.area}")
            console.print(f"   Cuisine: {', '.join(restaurant.cuisine)}")
            console.print(f"   Price for two: ₹{restaurant.price_for_two}")
            console.print(f"   Rating: {restaurant.rating}/5")
            console.print(f"   Reason: {restaurant.reason}")

    if response.booking:
        console.print("\n[bold cyan]Booking Information[/bold cyan]")
        console.print(response.booking.model_dump())


def main():
    console.print(
        "\n[bold magenta]RESTAURANT CONCIERGE AI AGENT[/bold magenta]\n"
    )

    # In a real application, obtain these from authenticated
    # application/session data.
    context = RestaurantRuntimeContext(
        customer_id="customer_001",
        session_id="session_001",
        channel="terminal",
        locale="en-IN",
        currency="INR",
    )

    messages = []

    # Carry custom state between invocations.
    # A database checkpointer will replace this manual approach later.
    agent_state = {
        "customer_preferences": {},
        "selected_restaurant": None,
        "booking_status": "not_started",
    }

    state_keys = [
        "customer_preferences",
        "selected_restaurant",
        "booking_status",
    ]

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                console.print("\n[bold green]Goodbye![/bold green]")
                break

            if not user_input:
                continue

            messages.append({
                "role": "user",
                "content": user_input,
            })

            result = run_agent(
                messages=messages,
                context=context,
                agent_state=agent_state,
            )

            # Update conversation history.
            messages = result["messages"]

            # Carry forward custom state.
            for key in state_keys:
                if key in result:
                    agent_state[key] = result[key]

            # Read validated structured response.
            structured_response = result.get("structured_response")

            print("\nStructured response type:")
            print(type(structured_response))

            print("\nStructured response:")
            print(structured_response.model_dump_json(indent=2))

            if structured_response:
                display_structured_response(structured_response)
            else:
                print_error(
                    "Agent did not return a structured response."
                )

        except KeyboardInterrupt:
            console.print("\n[bold yellow]Session interrupted.[/bold yellow]")
            break

        except Exception as exc:
            print_error(f"Agent error: {exc}")


if __name__ == "__main__":
    main()
