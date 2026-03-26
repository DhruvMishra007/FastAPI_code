# def insert_patient_data(name : str,age: int):
#     print(name)
#     print(age)
#     print('inserted into database')


# insert_patient_data('dhruv','30')
    

# def insert_patient_data(name: str,age:int):
#     if type(name) == str and type(age) == int:
#         if age<0:
#             raise ValueError('Age cant be negative')
#         else:
#             print(name)
#             print(age)
#             print('inserted into database')
#     else:
#         raise TypeError('Incorrect data type')
    


# def update_patient_data(name:str,age:int):
#     if type(name) == str and type(age) == int:
#         print(name)
#         print(age)
#         print('updated')
#     else:
#         raise TypeError("Incorrect data type")



        

# insert_patient_data('dhruv',30)        




# from pydantic import BaseModel

# class Patient(BaseModel):
#     name:str
#     age:int
#     # weight:float



# def insert_patient_data(patient:Patient):
#     print(patient.name)
#     print(patient.age)
#     print('inserted')

# def update_patient_data(patient:Patient):
#     print(patient.name)
#     print(patient.age)
#     print("updated")


# patient_info = {'name':'nitish','age':30}
# patient1 = Patient(**patient_info) 
# insert_patient_data(patient1)  

# update_patient_data(patient1)






from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated


class Patient(BaseModel):
    # name:str = Field(max_length=50)
    name:Annotated[str,Field(max_length=50,title='Name of the patient',description='Give the name of the patient in less than 50 chars',examples=['Dhruv','amit'])]
    email:EmailStr
    linkedin_url:AnyUrl
    age:int = Field(gt=0,lt=120)
    # weight:float = Field(gt=0)
    weight: Annotated[float,Field(gt=0,strict=True)]
    # married:Optional[bool]
    married:Annotated[bool,Field(default=None,description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]],Field(default=None,max_length=5)]
    contact_details:Dict[str,str]
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.allergies)
    print(patient.married)



patient_info = {'name':'Dhruv','email':'abc@gmail.com','linkedin_url':'http://linkedin.com/1322','age':'30','weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'1234567899'}}
patient1 = Patient(**patient_info)    
insert_patient_data(patient1)


