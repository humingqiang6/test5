import cv2
import numpy as np
import uuid
import os
import sys

def create_sample_image(filename):
    """Create a sample image with shapes and save it."""
    # Create a simple image (black background with a colored rectangle)
    image = np.zeros((400, 400, 3), dtype=np.uint8)
    
    # Draw a blue rectangle
    cv2.rectangle(image, (50, 50), (350, 350), (255, 0, 0), -1)
    
    # Draw a green circle
    cv2.circle(image, (200, 200), 100, (0, 255, 0), -1)
    
    # Draw a red line
    cv2.line(image, (0, 0), (400, 400), (0, 0, 255), 5)
    
    # Save the image
    cv2.imwrite(filename, image)
    return image

def load_and_display_image(image_path):
    """Load and display an image."""
    # Load an image
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return None
    
    # Save a copy with a random name
    random_filename = str(uuid.uuid4())[:8] + "_copy.jpg"
    cv2.imwrite(random_filename, image)
    print(f"Image copy saved as {random_filename}")
    
    # Display information about the image
    print(f"Image shape: {image.shape}")
    print("Display skipped in this environment (no GUI support).")
    
    return image

def main():
    # Check if an image path was provided as a command-line argument
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        print(f"Loading image from {image_path}")
        image = load_and_display_image(image_path)
    else:
        # No image provided, create a sample one
        random_filename = str(uuid.uuid4())[:8] + ".jpg"
        print(f"No image provided, creating a sample image: {random_filename}")
        image = create_sample_image(random_filename)
        print(f"Sample image saved as {random_filename}")
        print("Display skipped in this environment (no GUI support).")
        print(f"Image shape: {image.shape}")

if __name__ == "__main__":
    main()