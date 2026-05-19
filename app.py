import os
import base64
from datetime import datetime
from flask import Flask, request, render_template, jsonify
from werkzeug.utils import secure_filename
from database import init_db, save_image_metadata, get_all_images, delete_image, delete_all_images

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize database
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'image' not in request.files:
        return jsonify({'error': 'No image part'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file:
        filename = secure_filename(file.filename)
        # Create a unique filename based on current timestamp
        base, ext = os.path.splitext(filename)
        timestamp = datetime.now()
        unique_filename = f"{base}_{timestamp.strftime('%Y%m%d_%H%M%S')}{ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        file.save(filepath)
        
        # Save metadata to database
        save_image_metadata(unique_filename, timestamp)
        
        return jsonify({'message': 'File successfully uploaded'}), 201

@app.route('/upload_base64', methods=['POST'])
def upload_base64():
    data = request.json
    if not data or 'image' not in data:
        return jsonify({'error': 'No image data provided'}), 400
        
    image_data = data['image']
    if image_data.startswith('data:image'):
        # Format is typically "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
        image_data = image_data.split(',')[1]
        
    try:
        decoded_data = base64.b64decode(image_data)
        timestamp = datetime.now()
        unique_filename = f"capture_{timestamp.strftime('%Y%m%d_%H%M%S')}.jpg"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        
        with open(filepath, 'wb') as f:
            f.write(decoded_data)
            
        save_image_metadata(unique_filename, timestamp)
        return jsonify({'message': 'Image successfully saved'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/images', methods=['GET'])
def get_images():
    images = get_all_images()
    return jsonify(images)

@app.route('/api/images/<int:image_id>', methods=['DELETE'])
def delete_single_image(image_id):
    filename = delete_image(image_id)
    if filename:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'message': 'Image deleted successfully'}), 200
    return jsonify({'error': 'Image not found'}), 404

@app.route('/api/images', methods=['DELETE'])
def delete_all():
    filenames = delete_all_images()
    for filename in filenames:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(filepath):
            os.remove(filepath)
    return jsonify({'message': f'Deleted {len(filenames)} images successfully'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
