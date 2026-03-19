Here is the README for your `PRODIGY_ML_05` repository.

-----

# PRODIGY\_ML\_05: Food Recognition & Calorie Estimation

A computer vision project that uses a Convolutional Neural Network (CNN) to recognize different food items from images and estimates their nutritional content. This system is designed to assist users in tracking their dietary habits by automatically identifying food and providing calorie information.

## 📌 Project Overview

Automated food recognition is a challenging task due to the high variability in food appearance. This project builds a deep learning model trained on the **Food-101** dataset to classify food images into various categories. Furthermore, it maps the predicted class to a nutritional database to estimate the calorie count.

**Key Features:**

  * **Image Classification**: Identifies food items using a trained CNN model.
  * **Calorie Estimation**: Retrieves calorie data for the identified food item.
  * **Custom Training**: Includes scripts for training the model on custom or standard datasets.
  * **Inference Pipeline**: Simple interface to predict food type and calories from a single image.

## 📂 Dataset

The project is designed to be compatible with the **Food-101** dataset.

  * **Source:** [Food-101 Dataset](https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/)
  * **Classes:** 101 distinct food categories (e.g., apple\_pie, pizza, sushi, tacos, etc.).
  * **Structure:** 101,000 images (1,000 images per class).
  * **Note:** The code can also be adapted for smaller subsets or custom food datasets.

## 🛠️ Technologies Used

  * **Python**: Core programming language.
  * **TensorFlow/Keras or PyTorch**: (Check `requirements.txt` or `train.py` to confirm specific framework) Deep learning framework for model building.
  * **OpenCV**: For image preprocessing.
  * **NumPy & Pandas**: For data handling and nutritional database management.
  * **Matplotlib**: For visualizing training performance and predictions.

## 🚀 How to Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Harsh-4210/PRODIGY_ML_05.git
    cd PRODIGY_ML_05
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Train the Model:**
    If you want to train the model from scratch:
    ```bash
    python train.py
    ```
4.  **Run Prediction:**
    To identify a food item and get its estimated calories:
    ```bash
    python predict.py --image path/to/food_image.jpg
    ```
    *Output example: "Predicted: Pizza | Estimated Calories: 266 kcal/100g"*

## 📊 Methodology

1.  **Data Pipeline (`data_loader.py`):**
      * Loads images and splits them into training/validation sets.
      * Applies augmentation (rotation, zoom, flip) to improve generalization.
2.  **Model Architecture (`model_builder.py`):**
      * Uses a standard CNN architecture (like ResNet, MobileNet, or a custom sequential model).
      * Uses Softmax activation in the final layer for multi-class classification.
3.  **Calorie Mapping (`calorie_db.py`):**
      * A dictionary or database lookup that maps class labels (e.g., "hamburger") to their average nutritional values.

## 📈 Results

  * The model effectively distinguishes between visually distinct food items.
  * Accuracy depends on the dataset size and training epochs.
  * Provides a foundation for diet-tracking apps and smart refrigerator systems.

## 🤝 Contributing

Contributions are welcome\! Potential improvements:

  * Integrating a larger nutritional API (like USDA) for more accurate calorie data.
  * Adding object detection (YOLO) to recognize multiple food items in a single plate.
  * Building a mobile-friendly TFLite version.

## 📜 License

This project is open-source and available for educational purposes.
