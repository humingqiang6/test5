import random
import string
import os

def generate_random_filename(extension="vba"):
    """Generate a random filename with the specified extension"""
    # Generate a random string of 10 characters
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_string}.{extension}"

def save_vba_macro():
    # Read the VBA code from our existing file
    with open("/workspace/format_sheet.vba", "r") as f:
        vba_code = f.read()
    
    # Generate a random filename
    random_filename = generate_random_filename("vba")
    
    # Save the VBA code to the new file
    with open(f"/workspace/{random_filename}", "w") as f:
        f.write(vba_code)
    
    print(f"VBA macro saved to: /workspace/{random_filename}")
    return random_filename

if __name__ == "__main__":
    filename = save_vba_macro()
    print(f"Randomly named VBA file created: {filename}")