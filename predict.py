import pandas as pd
import pickle

#import ml model
with open("model/model_api.pkl", "rb") as file:
    model = pickle.load(file)

#MLflow will control in real life
Model_Version = "1.0.0"  # Example version, update as needed

category = model.classes_.tolist() #give list of categories that model can predict (power of Randomforest)

def predict_output(User_input:dict):

    input_data = pd.DataFrame(User_input)

    predicted_class = model.predict(input_data)[0]
    

    probability = model.predict_proba(input_data)[0] #in-built fn to find PB of all class

    
    best_prob_score = max(probability) #return highest probability score of that category

     # Create mapping: {class_name: probability}
    category_prob = dict(zip(category, map(lambda p: round(p, 4), probability)))

    return {
         "predicted_category": predicted_class, 
         "probability": best_prob_score, 
         "category_probabilities": category_prob
           }

