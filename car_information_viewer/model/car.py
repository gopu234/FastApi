from pydantic import BaseModel, Field
from typing import Optional, List

class Car(BaseModel):
    """Model for car information."""
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = Field(None, ge=1980, le=2026, description="Year of the car")
    price: Optional[float] = None
    engine: Optional[str] = "V4"
    autonomous: Optional[bool] = False
    sold: Optional[list[str]] = None