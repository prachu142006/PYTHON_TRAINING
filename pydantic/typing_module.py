from pydantic import BaseModel 
from typing import Optional
from pydantic import EmailStr


class User(BaseModel):
    age: int
    email: EmailStr
    is_active: bool
    nickname: Optional[str] = None


# Pydantic automatically validates and converts data
user_data = {
    "age": "25",            # String gets converted to int
    "email": "john@example.com",
    "is_active": "true"     # String gets converted to bool
}

user = User(**user_data)

print(user.age)         # 25 (as integer)
print(user.model_dump())  # Clean dictionary output