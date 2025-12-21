from pydantic import BaseModel, Field

class StudentBase(BaseModel):
    name: str
    age: int = Field(..., ge=5, le=100)