import random
import string


class Dart:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def __str__(self):
        return f"Dart(brand='{self.brand}', year={self.year})"


# Generate a random filename
random_filename = "dart_class_" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".py"

# Save the class to the randomly named file
with open(random_filename, 'w') as f:
    f.write("class Dart:\n")
    f.write("    def __init__(self, brand, year):\n")
    f.write("        self.brand = brand\n")
    f.write("        self.year = year\n\n")
    f.write("    def __str__(self):\n")
    f.write("        return f\"Dart(brand='{self.brand}', year={self.year})\"\n")

print(f"Class Dart has been saved to {random_filename}")