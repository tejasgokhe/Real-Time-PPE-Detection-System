import os
import glob
from database import violations_collection

def reset_system():
    print("Starting system reset...")
    
    # 1. Clear the MongoDB Cloud Database
    db_result = violations_collection.delete_many({})
    print(f"✅ Deleted {db_result.deleted_count} logs from MongoDB.")
    
    # 2. Clear the local encrypted files
    files = glob.glob("secure_storage/*.bin")
    for file in files:
        try:
            os.remove(file)
        except Exception as e:
            print(f"Error deleting {file}: {e}")
            
    print(f"✅ Deleted {len(files)} encrypted image files from local storage.")
    print("🚀 System successfully reset and ready for new detections!")

if __name__ == "__main__":
    confirm = input("Are you sure you want to delete all logs and images? (y/n): ")
    if confirm.lower() == 'y':
        reset_system()
    else:
        print("Reset cancelled.")