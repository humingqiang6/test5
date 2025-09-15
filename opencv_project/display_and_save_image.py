import cv2
import numpy as np
import uuid
import os

# Create a simple black image for demonstration (since we don't have an input image)
image = np.zeros((400, 400, 3), dtype=np.uint8)

# Add some shapes to make it interesting
cv2.rectangle(image, (50, 50), (200, 200), (0, 255, 0), -1)  # Green rectangle
cv2.circle(image, (300, 100), 50, (0, 0, 255), -1)           # Red circle
cv2.line(image, (0, 0), (400, 400), (255, 255, 255), 5)      # White diagonal line

# Display the image (this will only work in environments with display capabilities)
try:
    cv2.imshow('Generated Image', image)
    print("Press any key in the image window to continue...")
    cv2.waitKey(0)  # Wait for a key press
    cv2.destroyAllWindows()
except cv2.error as e:
    print("Display not available in this environment, but image processing will continue.")
    print("Error details:", str(e))

# Generate a random filename
random_filename = str(uuid.uuid4()) + ".jpg"

# Save the image
cv2.imwrite(random_filename, image)

print(f"Image saved as {random_filename}")

# Verify the file was saved
if os.path.exists(random_filename):
    print(f"File {random_filename} successfully saved!")
else:
    print("Error saving the file.")