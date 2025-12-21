class Student:
    def __init__(self, name: str, age: int, course: str, marks: float) -> None:
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def __str__(self) -> str:
        return f"Student(name={self.name}, course={self.course}, age={self.age}, marks={self.marks})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return False
        return (
            self.name == other.name
            and self.age == other.age
            and self.course == other.course
            and self.marks == other.marks
        )


class GraduateStudent(Student):
    def __init__(
        self,
        name: str,
        age: int,
        course: str,
        marks: float,
        thesis_topic: str,
        advisor: str,
    ) -> None:
        super().__init__(name, age, course, marks)
        self.thesis_topic = thesis_topic
        self.advisor = advisor

    def __str__(self) -> str:
        return (
            f"GraduateStudent(name={self.name}, course={self.course}, "
            f"age={self.age}, marks={self.marks}, "
            f"thesis_topic={self.thesis_topic}, advisor={self.advisor})"
        )