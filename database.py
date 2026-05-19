import sqlite3
from datetime import datetime

DB_FILE = 'dataset.db'

def init_db():
    """Initializes the SQLite database with the required tables."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS images
        (id INTEGER PRIMARY KEY AUTOINCREMENT, 
         filename TEXT, 
         timestamp DATETIME)
    ''')
    conn.commit()
    conn.close()

def save_image_metadata(filename: str, timestamp: datetime):
    """Saves image metadata to the database."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('INSERT INTO images (filename, timestamp) VALUES (?, ?)', 
             (filename, timestamp.strftime('%Y-%m-%d %H:%M:%S')))
    conn.commit()
    conn.close()

def get_all_images():
    """Retrieves all images from the database, ordered by timestamp descending."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT id, filename, timestamp FROM images ORDER BY timestamp DESC')
    rows = c.fetchall()
    conn.close()
    
    images = []
    for row in rows:
        # Format timestamp like "May 19, 2026 - 10:30 AM"
        try:
            dt = datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S')
            formatted_time = dt.strftime('%B %d, %Y - %I:%M %p')
        except ValueError:
            formatted_time = row['timestamp']
            
        images.append({
            'id': row['id'],
            'filename': row['filename'],
            'timestamp': f"Captured: {formatted_time}",
            'url': f'/static/uploads/{row["filename"]}'
        })
        
    return images

def delete_image(image_id: int):
    """Deletes an image from the database and returns its filename."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT filename FROM images WHERE id = ?', (image_id,))
    row = c.fetchone()
    filename = row[0] if row else None
    
    if filename:
        c.execute('DELETE FROM images WHERE id = ?', (image_id,))
        conn.commit()
    conn.close()
    return filename

def delete_all_images():
    """Deletes all images from the database and returns their filenames."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT filename FROM images')
    rows = c.fetchall()
    filenames = [row[0] for row in rows]
    
    c.execute('DELETE FROM images')
    conn.commit()
    conn.close()
    return filenames
