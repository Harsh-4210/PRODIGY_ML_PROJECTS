Here is the README for your `PRODIGY_ML_04` repository.

-----

# PRODIGY\_ML\_04: Hand Gesture Recognition

A deep learning project that develops a Convolutional Neural Network (CNN) to recognize and classify hand gestures from images. This system can identify gestures like "Palm", "Thumb", "Index", etc., which is foundational for creating intuitive human-computer interaction systems.

## 📌 Project Overview

Hand gesture recognition is a key technology in Human-Computer Interaction (HCI), allowing users to control devices without physical touch. This project utilizes the **LeapGestRecog** dataset to train a deep learning model capable of distinguishing between 10 different hand gestures.

**Key Goals:**

  * Load and preprocess a large dataset of infrared hand images.
  * Build and train a Convolutional Neural Network (CNN) for image classification.
  * Implement real-time or static inference to predict gestures from new images.

## 📂 Dataset

The project is designed to work with the **LeapGestRecog** dataset (subset or full version).

  * **Source:** [Kaggle - Hand Gesture Recognition Database](https://www.kaggle.com/gti-upm/leapgestrecog)
  * **Classes:** The dataset typically includes 10 distinct gestures:
      * 01\_palm
      * 02\_l
      * 03\_fist
      * 04\_fist\_moved
      * 05\_thumb
      * 06\_index
      * 07\_ok
      * 08\_palm\_moved
      * 09\_c
      * 10\_down
  * **Structure:** Images are essentially grayscale infrared photos of hands in various poses.

## 🛠️ Technologies Used

  * **Python**: Core programming language.
  * **PyTorch**: Deep learning framework for building and training the CNN.
  * **OpenCV (cv2)**: For image loading, preprocessing, and real-time webcam capture.
  * **NumPy**: For numerical operations and array handling.
  * **Scikit-learn**: For splitting the dataset and evaluating performance.

## 🚀 How to Run

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Harsh-4210/PRODIGY_ML_04.git
    cd PRODIGY_ML_04
    ```

2.  **Install dependencies:**

    ```bash
    pip install torch torchvision opencv-python numpy scikit-learn
    ```

3.  **Train the Model:**
    Run the training script to build the model from scratch.

    ```bash
    python train.py
    ```

    *This will save the trained weights to `gesture_cnn.pth`.*

4.  **Run Inference:**

      * **Static Image:** Predict gesture for a single image.
        ```bash
        python infer.py --image path/to/image.png
        ```
      * **Live Webcam:** Launch real-time recognition.
        ```bash
        python live_infer.py
        ```

## 📊 Methodology

1.  **Data Preprocessing:**
      * Images are resized (e.g., to 128x128 or 64x64).
      * Pixel values are normalized to the [0, 1] range.
      * Labels are one-hot encoded or mapped to integers.
2.  **Model Architecture (CNN):**
      * **Convolutional Layers**: Extract spatial features (edges, shapes) from the hand images.
      * **Pooling Layers**: Downsample the feature maps to reduce dimensionality.
      * **Fully Connected Layers**: Perform the final classification into one of the 10 gesture categories.
3.  **Training:**
      * Loss Function: CrossEntropyLoss.
      * Optimizer: Adam or SGD.
      * The model is trained over multiple epochs until validation accuracy stabilizes.

## 📈 Results

  * The model achieves high accuracy (often \>95% on this specific dataset) in distinguishing between the 10 distinct gestures.
  * Real-time performance allows for immediate feedback when testing with a webcam (lighting conditions may affect accuracy).

## 🤝 Contributing

Contributions are welcome\! Ideas for improvement include:

  * Adding data augmentation (rotation, flip) to improve robustness.
  * Implementing a hand tracking module (like MediaPipe) to crop the hand before classification.
  * converting the model to ONNX or TFLite for mobile deployment.

## 📜 License

This project is open-source and available for educational purposes.
