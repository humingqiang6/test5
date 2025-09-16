import cv2
import numpy as np

# Create a sample image (since we don't have an existing image file)
# Create a black image with a white rectangle and some text
image = np.zeros((400, 600, 3), dtype=np.uint8)
cv2.rectangle(image, (50, 50), (550, 350), (255, 255, 255), -1)
cv2.putText(image, 'OpenCV Demo', (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)

# Save the image
output_filename = 'output_sample.jpg'
cv2.imwrite(output_filename, image)
print(f"Image saved as {output_filename}")

# Now, let's load the saved image
loaded_image = cv2.imread(output_filename)
print("Image loaded successfully!")
print(f"Image shape: {loaded_image.shape}")

print("Script completed successfully!")