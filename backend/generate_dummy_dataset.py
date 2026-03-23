import os
import cv2
import numpy as np

dataset_dir = "dataset"
classes = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

# Create 5 dummy images per class
for cls in classes:
    class_dir = os.path.join(dataset_dir, cls)
    os.makedirs(class_dir, exist_ok=True)
    for i in range(5):
        # Generate random grayscale image (simulate a fingerprint)
        img = np.random.randint(0, 256, (128, 128), dtype=np.uint8)
        # Optionally, add random lines to mimic fingerprint patterns
        for _ in range(10):
            x1, y1 = np.random.randint(0,128,2)
            x2, y2 = np.random.randint(0,128,2)
            cv2.line(img, (x1, y1), (x2, y2), (255,), 1)
        cv2.imwrite(os.path.join(class_dir, f"img_{i}.jpg"), img)

print("Dummy dataset created successfully!")
