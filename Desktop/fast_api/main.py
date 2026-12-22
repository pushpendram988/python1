from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pathlib import Path as FilePath
import json 
from pydantic import BaseModel , Field, EmailStr, computed_field
from typing import Annotated, Optional , Literal


app = FastAPI()
DATA_FILE = FilePath(__file__).resolve().with_name("patients.json")

class Patient(BaseModel):
    
    id : Annotated[str , Field(..., description = 'id of the patient', examples = ['P001'])]
    name: Annotated[str , Field(..., description = 'name of the patient', examples = ['John Doe'])]
    city: Annotated[str , Field(..., description = 'city of the patient', examples = ['New York'])]
    age : Annotated[int , Field(..., gt =0, lt =120 , description = 'age is number)')]
    gender : Annotated[Literal['Male', 'Female','other'], Field(..., description = 'gender of the patient', examples = ['Male'])]
    weight : Annotated[float , Field(..., gt = 0, description = 'weight of the patientin kg', examples = [70.5])]
    height : Annotated[float , Field(...,gt =0, description = 'height of the patient in meters', examples = [175.0])]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi= round(self.weight / (self.height **2))
        return bmi
    @computed_field
    @property
    def verdict(self)-> str:
        if self.bmi < 18.5:
            return 'underweight'
        elif 18.5 <= self.bmi < 25:
            return 'normal weight'
        elif 25 <= self.bmi < 30:
            return 'overweight'
        else:
            return 'obese'
class PatientUpdate(BaseModel):
    name: Optional[str] = Field(None, description="Name of the patient")
    city: Optional[str] = Field(None, description="City of the patient")
    age: Optional[int] = Field(None, gt=0, lt=120, description="Age of the patient")
    gender: Optional[Literal['Male', 'Female', 'Other']] = Field(None, description="Gender of the patient")
    weight: Optional[float] = Field(None, gt=0, description="Weight of the patient in kg")
    height: Optional[float] = Field(None, gt=0, description="Height of the patient in meters")
        
def load_data():
    with DATA_FILE.open('r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with DATA_FILE.open('w') as f:
        json.dump(data, f, indent=4)

@app.post('/create_patient')
def create_patient(patient: Patient):
    # load the data from the json file
    data = load_data()
    # check if the patient already exists in the data
    if patient.id in data:
        raise HTTPException(status_code=400, detail='patient already exists')
    # new [patient] add to the database and save it to the json file
    data[patient.id] = patient.model_dump(exclude=['id'])
    
    # save the updated data back to the json file
    save_data(data)
    
    return JSONResponse(status_code =201 , content = {'message': 'patient created successfully'})

@app.get("/")
def home():
    return {"message": "Patient API is running"}

@app.put('/update_patient/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='patient not found')
    
    existing_patient_info = data[patient_id]
    
    updated_patient_info = patient_update.model_dump(exclude_unset= True)
    for key , value in updated_patient_info.items():
        existing_patient_info[key] = value
        
   #existing_patient_info -> pydantic object -> updated bmi and verdict
    existing_patient_info['id'] = patient_id
    patient_pydantic_object = Patient(**existing_patient_info)
    # pydantic object -> dict -> save to json file
    existing_patient_info = patient_pydantic_object.model_dump(exclude=['id'])
    # save the updated patient info back to the data dictionary
    data[patient_id] = existing_patient_info
    # save the data
    save_data(data)
    
    # if this ok 
    return JSONResponse(status_code=200, content={'message': 'patient updated successfully'})

@app.delete('/delete_patient/{patient_id}')
def delete_patient(patient_id: str):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='patient not found')
    
    del data[patient_id]
    save_data(data)
    
    return JSONResponse(status_code=200, content={'message': 'patient deleted successfully'})