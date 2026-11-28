
from uuid import uuid4
from langchain.tools import tool

from data.restaurants import RESTAURANTS
from app.core.logger import log_tool_start, log_tool_success


MOCK_BOOKINGS = {}


@tool
def check_availability(
    restaurant_id: str,
    booking_date: str,
    booking_time: str,
    party_size: int,
) -> dict:
    """
    Check mock reservation availability for a restaurant.
    """
    log_tool_start("check_availability")
    restaurant = next(
        (
            r for r in RESTAURANTS
            if r["id"] == restaurant_id
        ),
        None,
    )

    if not restaurant:
        return {"available": False, "reason": "Restaurant not found"}

    if party_size < 1 or party_size > 10:
        return {"available": False, "reason": "Invalid party size"}

    log_tool_success('check_availability')
    # Simulated availability, not a real restaurant inventory check.
    return {
        "available": True,
        "restaurant_id": restaurant_id,
        "date": booking_date,
        "time": booking_time,
        "party_size": party_size,
        "message": "Mock slot available",
    }


@tool
def create_booking(
    restaurant_id: str,
    customer_name: str,
    customer_phone: str,
    booking_date: str,
    booking_time: str,
    party_size: int,
) -> dict:
    """
    Create a mock restaurant reservation.

    Only call after checking availability and obtaining
    explicit customer confirmation.
    """
    log_tool_start('create_booking')

    restaurant = next(
        (
            r for r in RESTAURANTS
            if r["id"] == restaurant_id
        ),
        None,
    )

    if not restaurant:
        return {"success": False, "error": "Restaurant not found"}

    if party_size < 1 or party_size > 10:
        return {"success": False, "error": "Invalid party size"}

    if not customer_name.strip() or not customer_phone.strip():
        return {"success": False, "error": "Customer details required"}

    booking_id = str(uuid4())

    booking = {
        "booking_id": booking_id,
        "restaurant_id": restaurant_id,
        "restaurant_name": restaurant["name"],
        "customer_name": customer_name,
        "customer_phone": customer_phone,
        "booking_date": booking_date,
        "booking_time": booking_time,
        "party_size": party_size,
        "status": "confirmed",
    }

    MOCK_BOOKINGS[booking_id] = booking
    log_tool_success('create_booking')
    return {
        "success": True,
        "booking": booking,
    }


@tool
def get_booking(booking_id: str) -> dict:
    """
    Retrieve an existing mock reservation using its booking ID.
    """
    log_tool_start('get_booking')
    log_tool_success('get_booking')
    return MOCK_BOOKINGS.get(
        booking_id,
        {"error": "Booking not found"},
    )
