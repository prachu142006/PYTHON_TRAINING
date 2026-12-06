from pydantic import BaseModel, EmailStr, Field,ValidationError

class Student_registration(BaseModel):
   Name: str = Field(min_length=3,max_length=30)
   Age:int= Field(gt=18,description="must be greater than 18")
   email:EmailStr


try:
   name = input("Enter student name:")
   age= int(input("Entee student age:"))
   email=input("Enter student email:")

   item =Student_registration( Name = name,Age = age,email = email)

   print(item)
   print(item.model_dump())


except ValidationError as e:
  print('\nInvalid imput:',e)