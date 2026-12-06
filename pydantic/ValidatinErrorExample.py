from pydantic import BaseModel,ValidationError

class User(BaseModel):
    id:int
    name:str
    is_active:bool = True #even its in string pydantic converts into true

user = User(id="101",name="diya",) #id is in string but it gets converted into int
print(user.id)
print(user.is_active)

# try:
#     User(id="abc",name="Neha")
# except ValidationError as e:
#     print(e)