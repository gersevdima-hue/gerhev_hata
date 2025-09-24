from sqlmodel import SQLModel, Field
from datetime import date, datetime

class Bill(SQLModel, table=True):
    bill_id: int = Field(default=None, primary_key=True)
    apartment_id: int = Field(foreign_key="apartment.apartment_id")
    period_start: date
    period_end: date
    total_amount: float
    created_at: datetime = Field(default_factory=datetime.utcnow)