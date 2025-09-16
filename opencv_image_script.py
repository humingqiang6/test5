import cv2
import numpy as np
import uuid

# Create a simple image (black background with a white rectangle)
image = np.zeros((400, 400, 3), dtype=np.uint8)
cv2.rectangle(image, (100, 100), (300, 300), (255, 255, 255), -1)

# Save the image with a random name
random_filename = str(uuid.uuid4())[:8] + ".jpg"
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")