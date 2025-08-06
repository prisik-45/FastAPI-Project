from pydantic import BaseModel , Field, computed_field
from typing import List, Dict , Literal , Annotated

#build pydantic model to validate user input data
class User_input (BaseModel):
    
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the user')]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description='Height of the user')]
    income: Annotated[float, Field(..., gt=0, description='salary of the user ')]
    smoker: Annotated[bool, Field(..., description='Is user a smoker')]
    occupation: Annotated[Literal['retired','unemployed', 'employed'], Field(..., description='Occupation of the user')]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property
    def income_Lpa(self) -> float:
        return self.income / 100000
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age > 45:
            return 'old'
        else:
            return 'middled_age'
    
    @computed_field
    @property   
    def life_risk(self) -> str:
        if self.smoker and self.bmi> 30:
            return 'high'
        elif self.smoker or self.bmi > 24:
            return 'medium'
        else:
            return 'low'
 