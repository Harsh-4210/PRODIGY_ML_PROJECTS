import json
import numpy as np
import tensorflow as tf
from tensorflow import keras
from calorie_db import CalorieDatabase

IMG_SIZE = (224, 224)

def predict_image(img_path):
    model = keras.models.load_model("food_recognition_model.h5")

    with open("class_names.json") as f:
        class_names = json.load(f)

    calorie_db = CalorieDatabase()

    img = keras.preprocessing.image.load_img(img_path, target_size=IMG_SIZE)
    img_arr = keras.preprocessing.image.img_to_array(img)
    img_arr = np.expand_dims(img_arr, 0)

    preds = model.predict(img_arr)[0]
    top = np.argmax(preds)

    food_name = class_names[top]
    confidence = preds[top] * 100

    cal_info = calorie_db.get_calories(food_name)

    print("\n===== Prediction =====")
    print(f"Food: {cal_info['food_name']}")
    print(f"Confidence: {confidence:.2f}%")
    print(f"Calories: {cal_info['calories']} kcal")
    print("=======================\n")

if __name__ == "__main__":
    img = input("Enter image path: ")
    predict_image(img)
