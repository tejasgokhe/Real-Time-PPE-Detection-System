from ultralytics import YOLO

model = YOLO('best.pt')
results = model.predict("test_photo1.jpg", conf=0.05, save=True)

for box in results[0].boxes:
    print(f"Found: {model.names[int(box.cls[0])]} at {float(box.conf[0]):.2f} confidence")