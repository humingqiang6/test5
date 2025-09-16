import cv2
import numpy as np
import uuid
import os

# Generate a random image (300x300 pixels with 3 color channels)
height, width = 300, 300
image = np.random.randint(0, 256, (height, width, 3), dtype=np.uint8)

# Note: Skipping display in this environment as there is no GUI available
print("Skipping image display as there is no GUI available in this environment.")

# Generate a random filename
random_filename = str(uuid.uuid4()) + ".jpg"

# Save the image
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")

# Verify the file was saved
if os.path.exists(random_filename):
    print(f"File {random_filename} successfully saved.")
else:
    print(f"Failed to save {random_filename}")