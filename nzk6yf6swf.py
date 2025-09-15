import cv2
import numpy as np
import os

# Create a sample image (black image with a white rectangle and text)
image = np.zeros((400, 600, 3), dtype=np.uint8)

# Draw a white rectangle
cv2.rectangle(image, (50, 50), (550, 350), (255, 255, 255), -1)

# Add some text
cv2.putText(image, 'OpenCV Demo', (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)

# Save the image
cv2.imwrite('sample_output.jpg', image)
print("Image saved as sample_output.jpg")

# In environments without display capabilities, we skip showing the image
print("Note: Displaying images is skipped in this environment due to missing display capabilities.")
print("The script successfully created and saved an image named 'sample_output.jpg'")