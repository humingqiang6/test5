import cv2
import numpy as np
import os

# Create a sample image (black image with a white rectangle and some text)
image = np.zeros((400, 600, 3), dtype=np.uint8)

# Draw a white rectangle
cv2.rectangle(image, (50, 50), (550, 350), (255, 255, 255), -1)

# Add some text
cv2.putText(image, 'OpenCV Demo', (100, 200), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3)

# Try to display the image (will fail in environments without display)
try:
    # Check if we're in an environment with display capabilities
    if os.getenv('DISPLAY'):
        cv2.imshow('Sample Image', image)
        print("Press any key in the image window to continue...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("No display environment detected. Skipping image display.")
except Exception as e:
    print(f"Could not display image: {e}")
    print("Skipping image display and proceeding to save...")

# Save the image
cv2.imwrite('sample_output.jpg', image)
print("Image saved as 'sample_output.jpg'")