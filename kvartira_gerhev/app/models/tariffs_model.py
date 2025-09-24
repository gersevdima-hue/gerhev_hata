from sqlmodel import SQLModel, Field
from datetime import date

class Tariff(SQLModel, table=True):
    tariff_id: int = Field(default=None, primary_key=True)
    service_id: int = Field(foreign_key="service.service_id")
    region: str = Field(max_length=100)
    price: float
    valid_from: date
    valid_to: date