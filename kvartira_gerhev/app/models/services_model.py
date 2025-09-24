from sqlmodel import SQLModel, Field

class Service(SQLModel, table=True):
    __tablename__ = "services"
    service_id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    unit: str = Field(max_length=50)
    description: str