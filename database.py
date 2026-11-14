from pymongo import MongoClient
from datetime import datetime

# Replace this with your actual MongoDB Atlas connection string
MONGO_URI = "mongodb+srv://tejasgokhe190_db_user:PqXC6Dne5BKrDHVP@cluster0.4df2pfj.mongodb.net/?retryWrites=true&w=majority"

# Initialize the client and connect to a new database named 'ppe_compliance_db'
client = MongoClient(MONGO_URI)
db = client['ppe_compliance_db']
violations_collection = db['violations']

def log_violation(camera_id, violation_type, encrypted_image_path):
    """
    Creates a new NoSQL document for a safety violation and inserts it into the cloud database.
    """
    violation_document = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "camera_id": camera_id,
        "violation_type": violation_type,
        "encrypted_image_path": encrypted_image_path,
        "status": "Unresolved"
    }
    
    # Insert into MongoDB
    result = violations_collection.insert_one(violation_document)
    print(f"[DATABASE] Violation logged successfully. Document ID: {result.inserted_id}")
    return result.inserted_id

if __name__ == "__main__":
    # Test the connection by logging a fake violation
    log_violation("Cam_01", "Missing Helmet", "/secure_storage/enc_img_001.bin")