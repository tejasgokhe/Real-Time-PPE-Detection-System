import os
from cryptography.fernet import Fernet

# The file where your encryption key will be safely stored
KEY_FILE = 'secret.key'

def load_key():
    """Loads the existing key, or creates a new one if it doesn't exist."""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, 'wb') as key_file:
            key_file.write(key)
        return key
    else:
        with open(KEY_FILE, 'rb') as key_file:
            return key_file.read()

# Initialize the Fernet cipher suite with your key
key = load_key()
cipher_suite = Fernet(key)

def encrypt_image_data(image_bytes):
    """Encrypts raw image bytes into a secure binary format."""
    try:
        encrypted_data = cipher_suite.encrypt(image_bytes)
        return encrypted_data
    except Exception as e:
        print(f"Encryption failed: {e}")
        return None

def decrypt_image_data(encrypted_bytes):
    """Decrypts secure binary data back into raw image bytes."""
    try:
        decrypted_data = cipher_suite.decrypt(encrypted_bytes)
        return decrypted_data
    except Exception as e:
        print(f"Decryption failed: {e}")
        return None

import cv2
import time

def encrypt_and_save_frame(frame, output_dir="secure_storage"):
    """
    Takes an OpenCV video frame, encodes it as a JPEG, encrypts it, 
    and saves it as a secure binary file.
    """
    # 1. Ensure the secure storage folder exists
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # 2. Convert the OpenCV frame (numpy array) to JPEG image bytes
    success, buffer = cv2.imencode('.jpg', frame)
    if not success:
        print("❌ Error: Failed to encode video frame to JPEG.")
        return None
        
    image_bytes = buffer.tobytes()
    
    # 3. Encrypt the raw bytes using your existing Fernet logic
    encrypted_data = encrypt_image_data(image_bytes)
    if not encrypted_data:
        return None
        
    # 4. Generate a unique filename based on the current time
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"violation_{timestamp}.bin"
    filepath = os.path.join(output_dir, filename)
    
    # 5. Save the encrypted binary data to disk
    with open(filepath, "wb") as f:
        f.write(encrypted_data)
        
    # Return the filepath so app.py can log it in MongoDB
    return filepath    

def decrypt_frame(filepath):
    """
    Reads a secure binary file from disk, decrypts it, 
    and returns the raw image bytes.
    """
    if not os.path.exists(filepath):
        print(f"❌ Error: File not found at {filepath}")
        return None
        
    # 1. Read the encrypted binary data from the file
    with open(filepath, "rb") as f:
        encrypted_data = f.read()
        
    # 2. Use your existing decryption function to unlock it
    decrypted_bytes = decrypt_image_data(encrypted_data)
    
    return decrypted_bytes