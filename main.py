
from models.student_base import StudentBase
from models.student_record import StudentRecord
from models.student_model import StudentModel

def display_formatted_report(record: StudentRecord):
    print()
    print("Graduate Student:", f"Name: {record.name}, Course: {record.course}")
    print("Grade:", record.grade, "ID:", record.id)
    print()
    print("Dataclass Record:")
    print(record.to_json())
    print()

def main():
    base = StudentBase(name="Kiran", course="MSC Data Science", grade="A+", id="STU-3711")
    record = StudentRecord(
        name=base.name,
        course=base.course,
        grade=base.grade,
        id=base.id,
        age=19,
        marks=78.0,
        guardian_mobile="9876543210"
    )

    validated = StudentModel(
        name=record.name,
        course=record.course,
        age=record.age,
        marks=record.marks,
        guardian_mobile=record.guardian_mobile
    )

    display_formatted_report(record)
    print("Validated Model Data (as JSON):")
    print(validated.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
