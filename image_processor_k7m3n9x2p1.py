import cv2
import numpy as np
import random
import string
import os

def generate_random_filename(length=10):
    """Generate a random filename with .jpg extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return random_name + ".jpg"

def main():
    # Load the image
    image_path = '/workspace/sample_image.jpg'
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    # Display information about the image
    print(f"Image loaded successfully. Shape: {image.shape}")
    
    # In a headless environment, we'll skip the display step
    print("Running in headless environment, skipping image display.")
    
    # Generate a random filename for saving
    random_filename = generate_random_filename()
    save_path = f'/workspace/{random_filename}'
    
    # Save the image with a random name
    success = cv2.imwrite(save_path, image)
    
    if success:
        print(f"Image saved successfully as {random_filename}")
    else:
        print("Error: Could not save the image")
    
    # List all jpg files in the workspace to verify
    jpg_files = [f for f in os.listdir('/workspace') if f.endswith('.jpg')]
    print(f"All JPG files in workspace: {jpg_files}")

if __name__ == "__main__":
    main()