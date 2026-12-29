# pydantic demo
from pydantic import BaseModel

# all pydantic classes must be inherited from BaseModel.
#   then pydantic will perform the validation
#   pydantic generates default __init__() and __str__().
# "usually" pydanic models are used to only represent data (not business logic)
#   so it contains only fields, not methods
class Person(BaseModel):
    id: int
    name: str
    age: int

p1 = Person(id=7, name="James Bond", age=65)
print("p1 =>", p1)
p2 = Person(id=10, name="Sachin Tendulkar", age=56.6) # Error: 56.6 is not int
print("p2 =>", p2)
