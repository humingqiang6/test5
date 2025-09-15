import cv2
import numpy as np
import uuid
import os

# Create a simple image (black background with a colored rectangle)
image = np.zeros((400, 400, 3), dtype=np.uint8)

# Draw a blue rectangle
cv2.rectangle(image, (50, 50), (350, 350), (255, 0, 0), -1)

# Draw a green circle
cv2.circle(image, (200, 200), 100, (0, 255, 0), -1)

# Draw a red line
cv2.line(image, (0, 0), (400, 400), (0, 0, 255), 5)

# Generate a random filename
random_filename = str(uuid.uuid4())[:8] + ".jpg"

# Save the image
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")

# In this environment, we'll skip the display step since there's no GUI support
print("Display skipped in this environment (no GUI support).")
print("The image was saved successfully.")

# Verify the file was saved
if os.path.exists(random_filename):
    print(f"File {random_filename} successfully saved.")
    # Show image information
    saved_image = cv2.imread(random_filename)
    print(f"Saved image shape: {saved_image.shape}")
else:
    print(f"Error: File {random_filename} was not saved.")