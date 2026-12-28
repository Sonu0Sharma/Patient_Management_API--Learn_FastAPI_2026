from pydantic import BaseModel, Field, computed_field
from typing import Literal, Optional, Annotated
# Library


# Literal from Python's typing module: is used to restrict a variable or Pydantic model field to only a specific set of allowed values.



# Pydantic class models

class Patient(BaseModel):

    id: str= Field(description='ID of the patient', examples=['P001'])
    name: str= Field(description="Name of the Patient", examples=["Naman"])
    city: str= Field(description="City where the patient currently lives")
    age: int= Field(gt=0, lt=200, description="Age of the Patient")
    gender: Literal['male','female','trans'] = Field(description='Gender of the patient')
    height: float= Field(gt=0, description="Height of the Patient in Meter")
    weight: float= Field(gt=0, description="Weight of the Patient in Kg")


    @computed_field(return_type=float)
    @property
    def bmi(self):
        bmi = round((self.weight)/(self.height **2), 2)
        return bmi


    @computed_field
    @property
    def verdict(self) -> str:
        if (self.bmi<18.5):
            return "Underweight"
        elif(self.bmi<25):
            return "Normal"
        elif(self.bmi<30):
            return 'Overweight'
        else:
            return "Obese"




# second data model class

class PatientUpdate(BaseModel):

    name: Optional[str]= Field(default=None)
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(gt=0, lt=200, default=None)]
    gender: Annotated[Optional[Literal['male','female','trans']], Field(default=None)]
    height: Annotated[Optional[float], Field(gt=0, default=None)]
    weight: Annotated[Optional[float], Field(gt=0, default=None)]