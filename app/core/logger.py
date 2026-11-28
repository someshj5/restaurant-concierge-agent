
from rich.console import Console
from rich.logging import RichHandler
from rich.theme import Theme
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint
import logging

theme = Theme({
    "info": "cyan",
    "success": "bold green",
    "warning": "bold yellow",
    "error": "bold red",
    "agent": "bold magenta",
    "tool": "bold blue",
})

console = Console(theme=theme)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[
        RichHandler(
            console=console,
            rich_tracebacks=True,
            show_time=True,
            show_path=False,
            markup=True,
        )
    ],
)

logger = logging.getLogger("restaurant_agent")


def print_agent(message: str):
    console.print(
        Panel(message, title="🤖 Restaurant Agent", border_style="magenta")
    )


def print_tool(tool_name: str, status: str):
    console.print(
        f"[tool]🔧 Tool:[/tool] [bold white]{tool_name}[/bold white] "
        f"[success]{status}[/success]"
    )


def print_success(message: str):
    console.print(f"[success]✓ {message}[/success]")


def print_error(message: str):
    console.print(f"[error]✗ {message}[/error]")

def log_tool_start(tool_name: str):
    console.print(
        f"[bold blue]🔧 TOOL STARTED:[/bold blue] {tool_name}"
    )


def log_tool_success(tool_name: str):
    console.print(
        f"[bold green]✓ TOOL COMPLETED:[/bold green] {tool_name}"
    )