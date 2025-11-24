# utilities.py - Collection of helper functions (loading data, saving models, evaluation metrics, logging).


import pandas as pd
import numpy as np
import pickle
import config
import json
import pickle


class Diabetic():
    def __init__(self,Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age):
        self.Glucose = Glucose
        self.BloodPressure = BloodPressure
        self.SkinThickness = SkinThickness
        self.Insulin = Insulin
        self.BMI = BMI
        self.DiabetesPedigreeFunction = DiabetesPedigreeFunction
        self.Age = Age

    def load_model(self):
        with open(config.MODEL_PATH,'rb') as file:
            self.model = pickle.load(file)
        
        with open(config.PROJECT_DATA_PATH,'r') as file:
            self.project_data = json.load(file)

        with open(config.SCALER_PATH,'rb') as file:
            self.scaler = pickle.load(file)
        

    def predict_diabetes(self):
        self.load_model()
        array = pd.Series(np.zeros(len(self.project_data["columns"])),index = self.project_data["columns"])
        array["Glucose"] = self.Glucose
        array["BloodPressure"] = self.BloodPressure
        array["SkinThickness"] = self.SkinThickness
        array["Insulin"] = self.Insulin
        array["BMI"] = self.BMI
        array["DiabetesPedigreeFunction"] = self.DiabetesPedigreeFunction
        array["Age"] = self.Age

        array = self.scaler.transform([array.values])
        prediction = self.model.predict(array)[0]


        if prediction == 1:
            prediction = "The person is diabetic"
        elif prediction == 0:
            prediction = "The person is not diabetic"
        return prediction
    

if __name__ == "__main__":
        
    Glucose = 120
    BloodPressure = 80
    SkinThickness = 15
    Insulin = 100
    BMI = 30
    DiabetesPedigreeFunction = 0.4
    Age = 50

    test_diabetes = Diabetic(Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age)
    prediction = test_diabetes.predict_diabetes()


    print("**"*15)
    print(prediction)
    print("**"*15)

