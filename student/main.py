from student.models.student_model import StudentModel
from student.models.student_record import StudentRecord

def main():
    record = StudentRecord()

    student1 = StudentModel(
        name="Ravi",
        age=20,
        course="Python",
        marks=88.5,
        guardian_mobile="9876543210"
    )

    student2 = StudentModel(
        name="Anita",
        age=22,
        course="Data Science",
        marks=91.0,
        guardian_mobile="9123456789"
    )

    record.add_student(student1)
    record.add_student(student2)

    for s in record.report():
        print(s)

if __name__ == "__main__":
    main()
