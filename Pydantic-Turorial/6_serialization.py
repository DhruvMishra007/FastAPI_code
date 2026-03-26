from pydantic import BaseModel

class Address(BaseModel):

    city:str
    state:str
    pin:str


class Patient(BaseModel):

    name:str
    gender:str
    age:int
    address:Address


address_dict = {'city':'gurgaon','state':'haryana','pin':'123456'}

address1 = Address(**address_dict)

patient_dict = {'name':'dhruv','gender':'male','age':35,'address':address1}

patient1 = Patient(**patient_dict)

# temp = patient1.model_dump()
# temp = patient1.model_dump_json()
# temp = patient1.model_dump(include=['name','gender'])
# temp = patient1.model_dump(exclude=['name','gender'])
temp = patient1.model_dump(exclude={'address':['state']})


print(temp)
print(type(temp))