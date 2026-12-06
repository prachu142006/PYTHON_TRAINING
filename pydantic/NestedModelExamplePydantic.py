from pydantic import BaseModel

class Address(BaseModel):
    city:str
    zip_code:str

class Customer(BaseModel):
    name:str
    address:Address

data = {
    "name":"john",
    "address":{"city":"Mumbai","zip_code":"400001"}


}

customer = Customer(**data)
print(customer)
print(customer.address.city) #output:Mumbai


