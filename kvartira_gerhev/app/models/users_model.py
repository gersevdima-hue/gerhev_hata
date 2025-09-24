from sqlmodel import SQLModel, Field
from datetime import datetime

class User(SQLModel, table=True):
    user_id: int = Field(default=None, primary_key=True)
    full_name: str = Field(max_length=255)
    email: str = Field(max_length=255, unique=True)
    password_hash: str
    role: str = Field(max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)