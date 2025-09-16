import cv2
import numpy as np
import os

# Create a sample image (black image with a white rectangle and text)
image = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.rectangle(image, (100, 100), (500, 300), (255, 255, 255), -1)
cv2.putText(image, 'OpenCV Demo', (150, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

# Save the image
cv2.imwrite('sample_image.jpg', image)
print("Sample image created and saved as 'sample_image.jpg'")

# Load the image
loaded_image = cv2.imread('sample_image.jpg')

# Display information about the image
print(f"Image shape: {loaded_image.shape}")
print("Display functionality is disabled in this environment")

# Save a copy with a different name
cv2.imwrite('sample_image_copy.jpg', loaded_image)
print("Image copy saved as 'sample_image_copy.jpg'")

# Verify the files were created
if os.path.exists('sample_image.jpg'):
    print("Original image file exists")
    
if os.path.exists('sample_image_copy.jpg'):
    print("Copy image file exists")