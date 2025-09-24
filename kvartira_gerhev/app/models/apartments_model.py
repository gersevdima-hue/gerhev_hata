from sqlmodel import SQLModel, Field


class Apartment(SQLModel, table=True):
    apartment_id: int = Field(default=None, primary_key=True)
    house_id: int = Field(foreign_key="house.house_id")
    apartment_number: str = Field(max_length=20)
    area: float
    floor: int
    residents_count: int