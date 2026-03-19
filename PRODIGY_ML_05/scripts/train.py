import json
import tensorflow as tf
from data_loader import load_datasets
from model_builder import build_food_model

# 🔥 Correct Food-11 training directory
DATA_DIR = "data/food-11/training"

IMG_SIZE = (224, 224)
BATCH_SIZE = 32

def train_model():
    train_ds, val_ds, class_names = load_datasets(
        DATA_DIR, IMG_SIZE, BATCH_SIZE
    )

    model, base = build_food_model(len(class_names), IMG_SIZE)

    model.compile(
        optimizer=tf.keras.optimizers.Adam(0.001),
        loss="categorical_crossentropy",
        metrics=[
            "accuracy",
            tf.keras.metrics.TopKCategoricalAccuracy(k=3)
        ]
    )

    print("\n===== Stage 1: Training =====")
    model.fit(train_ds, validation_data=val_ds, epochs=50)

    model.save("food_recognition_model.h5")

    with open("class_names.json", "w") as f:
        json.dump(class_names, f)

    print("\n🎉 Training Finished!")
    print("📦 Saved: food_recognition_model.h5")
    print("📄 Saved: class_names.json")

if __name__ == "__main__":
    train_model()
