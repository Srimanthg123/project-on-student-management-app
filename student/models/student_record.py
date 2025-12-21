from student.models.student_model import StudentModel

class StudentRecord:
    def __init__(self):
        self.students: list[StudentModel] = []

    def add_student(self, student: StudentModel):
        self.students.append(student)

    def report(self):
        return [student.model_dump() for student in self.students]
