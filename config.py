# config.py is a centralized configuration file in ML projects that defines key parameters (like learning rate, batch size, file paths, and model save locations) to avoid hardcoding values in different scripts and to make experiments easier to manage.

import os


MODEL_PATH = ("artifacts/knn_model_diabetic.pickle")
PROJECT_DATA_PATH = os.path.join("artifacts","project_data.json")
SCALER_PATH = os.path.join("artifacts","data_scaler.pkl")



PORT_NUMBER = 8080
HOST = "0.0.0.0"
