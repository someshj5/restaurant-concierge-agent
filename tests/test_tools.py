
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


def main():

    print("\n--- RESTAURANT SEARCH ---")

    results = search_restaurants.invoke({
        "city": "Mumbai",
        "cuisine": "Indian",
        "max_budget": 3000,
    })

    print(results)

    print("\n--- RESTAURANT DETAILS ---")

    details = get_restaurant_details.invoke({
        "restaurant_id": "rest_001"
    })

    print(details)

    print("\n--- CUISINES ---")

    cuisines = list_restaurant_cuisines.invoke({
        "city": "Mumbai"
    })

    print(cuisines)

    print("\n--- AVAILABILITY ---")

    availability = check_availability.invoke({
        "restaurant_id": "rest_001",
        "booking_date": "2026-12-01",
        "booking_time": "19:30",
        "party_size": 2,
    })

    print(availability)

    print("\n--- CREATE BOOKING ---")

    booking_result = create_booking.invoke({
        "restaurant_id": "rest_001",
        "customer_name": "Test Customer",
        "customer_phone": "9999999999",
        "booking_date": "2026-12-01",
        "booking_time": "19:30",
        "party_size": 2,
    })

    print(booking_result)

    print("\n--- GET BOOKING ---")

    booking_id = booking_result["booking"]["booking_id"]

    print(get_booking.invoke({
        "booking_id": booking_id
    }))


if __name__ == "__main__":
    main()
