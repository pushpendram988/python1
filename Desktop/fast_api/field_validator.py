from pydantic import BaseModel, Field, EmailStr , AnyUrl , field_validator, validator
from typing import Dict, Optional ,List, Annotated 
# Field is used to add validation and metadata to the model fields. It allows you to specify constraints, default values, descriptions, and other attributes for the fields in your Pydantic models.

class Patient(BaseModel):
    name: str = Field(..., max_length = 50, description = 'name of the patient for example John Doe')
    email : Optional[EmailStr] = None
    age: int 
    linkedIn_url : Optional[AnyUrl] = None
    weight : Annotated[Optional[float], Field(default = None ,gt = 0 , strict = True)]
    married : Optional[bool] = None
    allergies : Optional[list[str]] = None
    contact_details : Optional[dict[str,str]] = None

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        valid_domains = ['hdfc.com','icic.com']
        domains = value.split('@')[-1]
        if domains not in valid_domains:
            raise ValueError(f'hit the right domains {valid_domains}')
        return value
    @field_validator('age' ,mode = 'after')
    @classmethod
    def validate_age(cls, value):
        if 0< value <100:
            return value
        raise ValueError('age should be between 0 and 100')

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.linkedIn_url)
    print(patient.age)
    print(patient.married)
    print(patient.allergies)
    print(patient.email)
    print(patient.contact_details)
    print("inserted")
patient_info = {'name': 'mahadev','age': 90 , 'married': True, 'email':'mahadev@hdfc.com',
                'linkedIn_url':'https://www.linkedin.com/in/pushpendram988/','weight': 67.9,
                'allergies': ['dust','pool'], 'contact_details': {'phone': '1234567890', 'address': '123 Main St'}}
patient1 = Patient(**patient_info)
insert_patient_data(patient1)