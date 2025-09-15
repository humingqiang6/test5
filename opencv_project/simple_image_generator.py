import cv2
import numpy as np
import uuid

# Create a simple black image for demonstration
image = np.zeros((400, 400, 3), dtype=np.uint8)

# Add some shapes to make it interesting
cv2.rectangle(image, (50, 50), (200, 200), (0, 255, 0), -1)  # Green rectangle
cv2.circle(image, (300, 100), 50, (0, 0, 255), -1)           # Red circle
cv2.line(image, (0, 0), (400, 400), (255, 255, 255), 5)      # White diagonal line

# Generate a random filename
random_filename = str(uuid.uuid4()) + ".jpg"

# Save the image
cv2.imwrite(random_filename, image)

print(f"Image successfully generated and saved as {random_filename}")
print("The image contains a green rectangle, a red circle, and a white diagonal line.")