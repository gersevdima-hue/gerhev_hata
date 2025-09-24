from sqlmodel import SQLModel, Field
from datetime import date

class Meter(SQLModel, table=True):
    meter_id: int = Field(default=None, primary_key=True)
    apartment_id: int = Field(foreign_key="apartment.apartment_id")
    service_id: int = Field(foreign_key="service.service_id")
    installation_date: date
    is_active: bool