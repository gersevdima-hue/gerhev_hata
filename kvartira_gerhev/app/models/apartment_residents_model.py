from sqlmodel import SQLModel, Field

class ApartmentResident(SQLModel, table=True):
    resident_id: int = Field(default=None, primary_key=True)
    apartment_id: int = Field(foreign_key="apartment.apartment_id")
    user_id: int = Field(foreign_key="user.user_id")
    role_in_apartment: str = Field(max_length=50)