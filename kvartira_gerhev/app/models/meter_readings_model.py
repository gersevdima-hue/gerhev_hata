from sqlmodel import SQLModel, Field
from datetime import date

class MeterReading(SQLModel, table=True):
    reading_id: int = Field(default=None, primary_key=True)
    meter_id: int = Field(foreign_key="meter.meter_id")
    reading_date: date
    value: float