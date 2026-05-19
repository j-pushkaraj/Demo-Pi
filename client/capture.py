import cv2
import requests
import time
from datetime import datetime

# Configuration
SERVER_URL = "http://127.0.0.1:5001/upload" # Change this to the Flask server's IP if running remotely
CAMERA_INDEX = 0 # Use 0 for default laptop/pi camera

def capture_and_upload():
    print("Initializing camera...")
    cap = cv2.VideoCapture(CAMERA_INDEX)
    
    # Allow camera to warm up
    time.sleep(2)
    
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print("Capturing frame...")
    ret, frame = cap.read()
    
    if not ret:
        print("Error: Could not read frame.")
        cap.release()
        return
        
    # Generate a filename based on current time
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"capture_{timestamp}.jpg"
    
    # Encode frame as JPEG
    success, encoded_image = cv2.imencode('.jpg', frame)
    if not success:
        print("Error: Could not encode image.")
        cap.release()
        return
        
    print(f"Uploading {filename} to {SERVER_URL}...")
    
    # Create the payload for the request
    files = {
        'image': (filename, encoded_image.tobytes(), 'image/jpeg')
    }
    
    try:
        response = requests.post(SERVER_URL, files=files)
        if response.status_code == 201:
            print("Upload successful!")
        else:
            print(f"Upload failed with status code: {response.status_code}")
            print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to server: {e}")
        
    cap.release()
    print("Done.")

if __name__ == "__main__":
    capture_and_upload()
