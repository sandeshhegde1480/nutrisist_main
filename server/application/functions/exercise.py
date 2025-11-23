import joblib
import sklearn
import numpy as np
from ..models import Profile, Physique, FoodHabit, Target, Work, Temperature, CalorieChart, GoogleFit, Genetics
path = "C:\\Users\\91827\\Desktop\\Research\\nutrisist\\distance_model.pkl"
model = joblib.load(path)

def predict_distance(stride: float, calories: int, bmi: float, weight: float):
    #params:
    #Stride in meters
    #Calories in Kcal
    #bmi in kg/m2
    # weight in Kg
    stride = np.log1p(stride)
    bmi = np.log1p(bmi)
    weight = np.log1p(weight)
    return np.expm1(model.predict([[stride, np.log1p(1800), bmi, weight]]))*calories/1800

def step_goal(user):
    row2 = Physique.objects.get(username=user)  # Physique

    stride= float(row2.stride)
    bmi = float(row2.bmi)
    weight = float(row2.weight)
    distance = round(predict_distance(stride, 250, bmi, weight )[0], 2)
    step_count = round((distance * 2*1000) / stride)
    return step_count
