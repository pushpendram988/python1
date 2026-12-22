#pydantic

from pydantic import BaseModel, Field, EmailStr , AnyUrl 
from typing import Dict, Optional ,List, Annotated 
# Field is used to add validation and metadata to the model fields. It allows you to specify constraints, default values, descriptions, and other attributes for the fields in your Pydantic models.

class Patient(BaseModel):
    name: str = Field(..., max_length = 50, description = 'name of the patient for example John Doe')
    email : Optional[EmailStr] = None
    age: int = Field(gt=0 , lt = 120 , description = 'age of the patient should be beetween 0 and 120')
    linkedIn_url : Optional[AnyUrl] = None
    weight : Annotated[Optional[float], Field(default = None ,gt = 0 , strict = True)]
    married : Optional[bool] = None
    allergies : Optional[list[str]] = None
    contact_details : Optional[dict[str,str]] = None
    


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.linkedIn_url)
    print(patient.age)
    print(patient.married)
    print(patient.allergies)
    print(patient.email)
    print(patient.contact_details)
    print("inserted")
patient_info = {'name': 'mahadev','age': 90, 'married': True, 'email':'mahadev@exaplle.com',
                'linkedIn_url':'https://www.linkedin.com/in/pushpendram988/','weight': 67.9,
                'allergies': ['dust','pool'], 'contact_details': {'phone': '1234567890', 'address': '123 Main St'}}
patient1 = Patient(**patient_info)
insert_patient_data(patient1)


def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.contact_details)
    print('record updated')
update_patient_data(patient1)

