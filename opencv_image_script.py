import cv2
import numpy as np
import random
import string

# Generate a random filename
def generate_random_filename():
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.png"

# Create a simple image (black background with a colored rectangle)
def create_sample_image():
    # Create a black image (300x300 pixels, 3 color channels)
    image = np.zeros((300, 300, 3), dtype=np.uint8)
    
    # Draw a blue rectangle
    cv2.rectangle(image, (50, 50), (250, 250), (255, 0, 0), -1)  # Filled blue rectangle
    
    # Draw a green circle
    cv2.circle(image, (150, 150), 50, (0, 255, 0), -1)  # Filled green circle
    
    # Add some text
    cv2.putText(image, 'OpenCV Demo', (70, 140), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    
    return image

# Main execution
if __name__ == "__main__":
    # Create a sample image
    img = create_sample_image()
    
    # Generate a random filename
    filename = generate_random_filename()
    
    # Save the image
    cv2.imwrite(filename, img)
    print(f"Image saved as {filename}")
    
    # Load the image
    loaded_img = cv2.imread(filename)
    
    # Try to display the image (will only work in environments with a display)
    # In headless environments, we'll just confirm the image was saved
    print("Image was saved successfully.")
    print("Displaying images requires a graphical environment.")
    
    print("Script completed successfully!")