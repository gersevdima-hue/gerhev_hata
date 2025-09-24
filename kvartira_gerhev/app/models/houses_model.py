from sqlmodel import SQLModel, Field


class House(SQLModel, table=True):
    house_id: int = Field(default=None, primary_key=True)
    address: str
    region: str = Field(max_length=100)