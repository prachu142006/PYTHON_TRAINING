from pydantic import BaseModel, EmailStr, Field

class Teacher(BaseModel):
    name: str
    salary: float = Field(gt=0, lt=90000)
    email: EmailStr


teacher = Teacher(
    name="diya shinde",
    salary=50000,
    email="xyz@example.com"
)

print(teacher)
print(teacher.model_dump())