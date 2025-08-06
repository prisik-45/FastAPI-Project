from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input_validation import User_input
from schema.prediction_validation import PredictionValidation
from model.predict import predict_output, Model_Version , model
import pandas as pd


app = FastAPI() 


#human readable   
@app.get("/")
def intro():
    return {"message": "Welcome to the Insurance Premium Prediction API"}
 
#machine readable
@app.get("/health")
def health_check(): 
    return JSONResponse(status_code=200, content={"status": "okk" , "version": Model_Version ,"model_loaded" : model is not None})

@app.post("/predict", response_model=PredictionValidation)
def predict_premium(data: User_input):

    input_data = pd.DataFrame([{
        
        "occupation": data.occupation,
        "BMI": data.bmi,
        "income_LPA": data.income_Lpa,
        "Age": data.age_group,
        "life_risk": data.life_risk
    }])
 
    prediction = predict_output(input_data)
    return JSONResponse(status_code=200, content={"response": prediction})
    