from dataclasses import dataclass, field
from typing import ClassVar


@dataclass
class StudentRecord:
    _id_counter: ClassVar[int] = 3700

    name: str
    course: str
    grade: str
    enrollment_id: str = field(init=False)

    def __post_init__(self) -> None:
        type(self)._id_counter += 1
        self.enrollment_id = f"STU-{type(self)._id_counter}"