from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json 
from pydantic import BaseModel , Field, EmailStr, computed_field
from typing import Annotated, Optional , Literal


app = FastAPI()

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
        
def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

def save_data(data):
    with open('patients.json', 'w') as f:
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