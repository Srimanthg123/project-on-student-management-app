from student.student_base import GraduateStudent
from student.student_record import StudentRecord
from student.student_model import StudentModel


def main() -> None:
    grad_student = GraduateStudent(
        name="Kiran",
        age=22,
        course="MSc Data Science",
        marks=85.0,
        thesis_topic="AI in Healthcare",
        advisor="Dr. Rao",
    )

    print("Graduate Student:", grad_student.name, "Course:", grad_student.course)
    print("Thesis Topic:", grad_student.thesis_topic)
    print()

    record = StudentRecord(
        name="Anita",
        course="Grade A+",
        grade="MSc Data Science",
    )

    print(
        "Dataclass Record:",
        record.name,
        "Grade:",
        record.course,
        "ID:",
        record.enrollment_id,
    )
    print()

    validated_student = StudentModel(
        name="Ravi Kumar",
        course="BCA",
        age=19,
        marks=78.0,
        guardian_mobile="9876543210",
    )

    print("Validated Model Data (as dict):")
    print(validated_student.dict())
    print("Validated Model Data (as JSON):")
    print(validated_student.json())


if __name__ == "__main__":
    main()