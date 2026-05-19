# Dataset Collection Viewer

A standalone, lightweight web application for capturing images from edge devices (like a Raspberry Pi) and displaying them in a beautiful web gallery.

## Features
- **Flask Backend:** Receives image uploads and stores metadata in an SQLite database.
- **Dynamic UI:** A responsive, glassmorphism-styled gallery built with Tailwind CSS.
- **Edge Capture Script:** A simple Python script using OpenCV and Requests to capture and POST images.

## Project Structure
- `app.py`: The Flask server that handles file uploads, routing, and serves the UI.
- `database.py`: Handles all SQLite database initialization, storage, and retrieval.
- `client/capture.py`: The client script to run on your edge device (or locally) to capture and send images.
- `templates/index.html`: The frontend web page.
- `requirements.txt`: Python dependencies.

## Setup Instructions

### 1. Set Up Environment & Install Dependencies
Navigate to your main project directory (where this README is located), create a virtual environment, activate it, and install the required Python packages:

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run the Server
Start the Flask application. It will automatically initialize the `dataset.db` SQLite database and create a `static/uploads/` directory to store the images.
```bash
python app.py
```
The gallery will be available at `http://127.0.0.1:5001/`.

### 3. Capture Images
Run the capture script to take a photo using your default webcam and upload it to the server.
```bash
python client/capture.py
```
*Note: If you are running `capture.py` on a separate device (like a Raspberry Pi), open `client/capture.py` and update the `SERVER_URL` variable to point to the IP address of the machine running your Flask server (e.g., `http://192.168.1.X:5001/upload`).*
