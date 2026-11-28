
from typing import Literal

from pydantic import BaseModel, Field


class RestaurantRecommendation(BaseModel):
    restaurant_id: str = Field(
        description="Unique restaurant ID from the restaurant database"
    )
    restaurant_name: str
    area: str
    cuisine: list[str]
    price_for_two: int = Field(ge=0)
    rating: float = Field(ge=0, le=5)
    vegetarian_friendly: bool
    features: list[str] = Field(default_factory=list)
    opening_hours: str
    reason: str = Field(
        description="Why this restaurant matches the customer's requirements"
    )


class BookingDetails(BaseModel):
    booking_id: str | None = None
    restaurant_name: str | None = None
    booking_date: str | None = None
    booking_time: str | None = None
    party_size: int | None = Field(default=None, ge=1)
    status: Literal[
        "pending",
        "confirmed",
        "cancelled",
        "failed",
    ] | None = None


class ConciergeResponse(BaseModel):
    intent: Literal[
        "restaurant_search",
        "restaurant_details",
        "booking",
        "preference_update",
        "general",
        "error",
    ]

    message: str = Field(
        description="Human-readable response to the customer"
    )

    restaurants: list[RestaurantRecommendation] = Field(
        default_factory=list,
        description="Restaurants verified through available tools"
    )

    selected_restaurant_id: str | None = None

    booking: BookingDetails | None = None

    follow_up_question: str | None = None
