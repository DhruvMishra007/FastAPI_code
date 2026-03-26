from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict

class Patient(BaseModel):

    name:str
    email:EmailStr
    age:int
    weight:float
    height:float
    married:bool
    allergies:List[str]
    contact_details:Dict[str,str]


    @computed_field
    @property
    def bmi(self)->float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.allergies)
    print(patient.married)
    print('BMI',patient.bmi)



patient_info = {'name':'Dhruv','email':'abc@hdfc.com','linkedin_url':'http://linkedin.com/1322','age':'65','weight':75.2,'height':1.72,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'1234567899','emergency':'12527'}}
patient1 = Patient(**patient_info)    
insert_patient_data(patient1)            