from app.agents.restaurant_agent import run_agent
from app.core.logger import (
    console,
    print_agent,
    print_success,
    print_error,
)

def main():
    print("=" * 55)
    print("RESTAURANT CONCIERGE AI AGENT")
    print("=" * 55)

    messages = []

    while True:
        console.print("\n[bold cyan]You:[/bold cyan] ", end="")
        user_input = input().strip()
        # user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            break

        if not user_input:
            continue

        messages.append({
            "role": "user",
            "content": user_input,
        })

        try:
            result = run_agent(messages)
            messages = result["messages"]


            print("\nAssistant:")
            print_agent(messages[-1].content)
            # messages[-1].pretty_print()

        except Exception as exc:
            print_error(str(exc))


if __name__ == "__main__":
    main()