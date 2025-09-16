import cv2
import numpy as np
import uuid
import os
import sys

def create_and_save_random_image():
    """
    Creates a random image using NumPy and saves it with a random filename.
    """
    # Generate a random image (300x300 pixels with 3 color channels)
    height, width = 300, 300
    image = np.random.randint(0, 256, (height, width, 3), dtype=np.uint8)
    
    # Generate a random filename
    random_filename = str(uuid.uuid4()) + ".jpg"
    
    # Save the image
    success = cv2.imwrite(random_filename, image)
    
    if success:
        print(f"Image saved as {random_filename}")
    else:
        print(f"Failed to save image as {random_filename}")
    
    return random_filename

if __name__ == "__main__":
    filename = create_and_save_random_image()
    print(f"Process completed. Check for file: {filename}")