from pydantic import Field
from student.models.student_base import StudentBase

class StudentModel(StudentBase):
    course: str
    marks: float = Field(..., ge=0, le=100)
    guardian_mobile: str