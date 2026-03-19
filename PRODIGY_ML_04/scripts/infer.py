import torch
from PIL import Image
from torchvision import transforms
from model import GestureCNN

# --- Configuration ---
# After (Correct)
IMG_PATH = r"C:\Users\Harsh Jain\Desktop\INTERNSHIP_PROJECTS\gesture-recognition\data\leapGestRecog\00\01_palm\frame_00_01_0002.png"  # Change this to your test image
MODEL_PATH = "gesture_cnn.pth"

# This map is based on your successful training run
# It maps the folder name (class) to the index the model outputs
CLASS_MAP = {
    '00': 0, '01': 1, '02': 2, '03': 3, '04': 4, 
    '05': 5, '06': 6, '07': 7, '08': 8, '09': 9
}
# We create an inverted map to look up the name from the index
IDX_TO_CLASS = {v: k for k, v in CLASS_MAP.items()}
# ---------------------

# Define the same transforms as in your training
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((128, 128)),
    transforms.ToTensor(),
])

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

# Load model
try:
    model = GestureCNN(num_classes=len(CLASS_MAP))
    model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
    model.to(device)
    model.eval()  # Set model to evaluation mode
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    exit()

# Load and process image
try:
    img = Image.open(IMG_PATH)
except FileNotFoundError:
    print(f"Error: Image not found at {IMG_PATH}")
    print("Please make sure the image exists and the path is correct.")
    exit()
    
# Apply transforms and add batch dimension (unsqueeze)
img_tensor = transform(img).unsqueeze(0).to(device)

# Predict
print("Running inference...")
with torch.no_grad():
    prediction = model(img_tensor)
    
    # Get the index of the highest probability
    predicted_index = prediction.argmax().item()
    
    # Get the name of the predicted gesture
    predicted_gesture = IDX_TO_CLASS.get(predicted_index, "Unknown")

print("\n--- Prediction ---")
print(f"Predicted Index: {predicted_index}")
print(f"Predicted Gesture: {predicted_gesture}")