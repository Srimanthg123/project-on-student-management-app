from pydantic import BaseModel, Field, validator


class StudentModel(BaseModel):
    name: str
    course: str
    age: int = Field(..., ge=5, le=100)
    marks: float = Field(..., ge=0, le=100)
    guardian_mobile: str

    @validator("name")
    def name_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v

    @validator("guardian_mobile")
    def valid_mobile(cls, v: str) -> str:
        digits = "".join(ch for ch in v if ch.isdigit())
        if len(digits) != 10:
            raise ValueError("Guardian mobile must be a 10-digit number")
        return digits