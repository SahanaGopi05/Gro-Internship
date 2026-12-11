from dataclasses import dataclass, asdict
import json


@dataclass
class Student:
    name: str
    marks: int

    @classmethod
    def from_string(cls, data):
        name, marks = data.split(",")
        return cls(name, int(marks))


# Create student
student = Student.from_string("Asha,82")

# Convert to dictionary
student_dict = asdict(student)
print("Dictionary:", student_dict)

# Convert to JSON
student_json = json.dumps(student_dict)
print("JSON:", student_json)

# Convert JSON back to Python dictionary
loaded_data = json.loads(student_json)

# Create Student object again
new_student = Student(**loaded_data)
print("Recreated object:", new_student)