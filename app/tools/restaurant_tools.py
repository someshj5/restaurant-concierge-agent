
from langchain.tools import tool
from data.restaurants import RESTAURANTS
from app.core.logger import log_tool_start, log_tool_success

@tool
def search_restaurants(
    city: str,
    cuisine: str | None = None,
    area: str | None = None,
    max_budget: int | None = None,
    min_rating: float | None = None,
) -> list[dict]:
    """
    Search restaurants by city, cuisine, area, budget and minimum rating.
    Use this tool when customers want restaurant recommendations.
    """
    log_tool_start("search_restaurants")

    results = []

    for restaurant in RESTAURANTS:

        if restaurant["city"].lower() != city.lower():
            continue

        if cuisine and not any(
            cuisine.lower() in item.lower()
            for item in restaurant["cuisine"]
        ):
            continue

        if area and area.lower() not in restaurant["area"].lower():
            continue

        if max_budget is not None:
            if restaurant["price_for_two"] > max_budget:
                continue

        if min_rating is not None:
            if restaurant["rating"] < min_rating:
                continue

        results.append(restaurant)

    log_tool_success("search_restaurants")
    return results


@tool
def get_restaurant_details(restaurant_id: str) -> dict:
    """
    Get complete details of a restaurant using its restaurant ID.
    """
    log_tool_start("get_restaurant_details")


    for restaurant in RESTAURANTS:
        if restaurant["id"] == restaurant_id:
            log_tool_success("get_restaurant_details")
            return restaurant

    return {"error": "Restaurant not found"}


@tool
def list_restaurant_cuisines(city: str) -> list[str]:
    """
    Get all unique cuisines available in a city.
    """
    log_tool_start("list_restaurant_cuisines")
    cuisines = set()

    for restaurant in RESTAURANTS:
        if restaurant["city"].lower() == city.lower():
            cuisines.update(restaurant["cuisine"])

    log_tool_success("list_restaurant_cuisines")
    return sorted(cuisines)
