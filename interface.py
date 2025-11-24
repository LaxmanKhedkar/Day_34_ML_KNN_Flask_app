# It is front interface of the project

from flask import Flask, jsonify, request, render_template
import config
from utilities import Diabetic

app = Flask(__name__)

@app.route('/')
def home():
    return "Welecome to Diabetic Prediction APP"

@app.route("/predict_diabetes", methods = ["POST"])
def get_prediction():
    data = request.form
    Glucose = eval(data['Glucose'])
    BloodPressure = eval(data['BloodPressure'])
    SkinThickness = eval(data['SkinThickness'])
    Insulin = eval(data['Insulin'])
    BMI = eval(data['BMI'])
    DiabetesPedigreeFunction = eval(data['DiabetesPedigreeFunction'])
    Age = eval(data['Age'])


    diabetes_test = Diabetic(Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age)
    prediction = diabetes_test.predict_diabetes()

    print("+**"*15)
    print(prediction)
    print("+**"*15)


    return jsonify({"Result": prediction})

if __name__ == "__main__":
    app.run(debug = True, host = config.HOST, port = config.PORT_NUMBER)

