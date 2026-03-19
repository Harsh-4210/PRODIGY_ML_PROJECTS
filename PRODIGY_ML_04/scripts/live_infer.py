import torch
import cv2
import numpy as np
from PIL import Image
from torchvision import transforms
from model import GestureCNN

# --- Configuration ---
MODEL_PATH = "gesture_cnn.pth"

# This map is based on your successful training run
CLASS_MAP = {
    '00': 0, '01': 1, '02': 2, '03': 3, '04': 4, 
    '05': 5, '06': 6, '07': 7, '08': 8, '09': 9
}
# We create an inverted map to look up the name from the index
IDX_TO_CLASS = {v: k for k, v in CLASS_MAP.items()}

# Define the same transforms as in your training
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((128, 128)),
    transforms.ToTensor(),
])

# --- Load Model ---
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")

model = GestureCNN(num_classes=len(CLASS_MAP))
model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
model.to(device)
model.eval()  # Set model to evaluation mode
print("Model loaded successfully.")

# --- Setup Webcam ---
cap = cv2.VideoCapture(0)  # 0 is usually the default webcam
if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# Region of Interest (ROI) coordinates
roi_x1, roi_y1 = 300, 100
roi_x2, roi_y2 = 600, 400

print("\nStarting webcam feed. Place your gesture inside the green box.")
print("Press 'q' to quit.")

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    if not ret:
        break
        
    # Flip the frame horizontally (like a mirror)
    frame = cv2.flip(frame, 1)
    
    # Draw the ROI box on the frame
    cv2.rectangle(frame, (roi_x1, roi_y1), (roi_x2, roi_y2), (0, 255, 0), 2)
    
    # Extract the ROI
    roi = frame[roi_y1:roi_y2, roi_x1:roi_x2]
    
    # --- Prepare Image for Model ---
    # Convert the ROI (which is a NumPy array) to a PIL Image
    # The model expects grayscale, so we convert it
    pil_img = Image.fromarray(cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY))
    
    # Apply transforms and add batch dimension
    img_tensor = transform(pil_img).unsqueeze(0).to(device)

    # --- Predict ---
    predicted_gesture = "..."
    try:
        with torch.no_grad():
            prediction = model(img_tensor)
            predicted_index = prediction.argmax().item()
            predicted_gesture = IDX_TO_CLASS.get(predicted_index, "Unknown")
            
            # Optional: Get probability/confidence
            # prob = torch.nn.functional.softmax(prediction, dim=1)[0][predicted_index]
            # predicted_gesture = f"{predicted_gesture} ({prob.item()*100:.2f}%)"

    except Exception as e:
        print(f"Inference error: {e}")
        pass

    # --- Display Prediction ---
    # Put the text on the main frame
    cv2.putText(
        frame, 
        f"Prediction: {predicted_gesture}", 
        (10, 50),  # Position of the text
        cv2.FONT_HERSHEY_SIMPLEX, 
        1,         # Font scale
        (255, 255, 255), # Color (white)
        2          # Thickness
    )

    # Show the frame in a window
    cv2.imshow("Gesture Recognition", frame)

    # Check for 'q' key to quit the loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# --- Cleanup ---
cap.release()
cv2.destroyAllWindows()
print("Webcam feed closed.")