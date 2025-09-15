import xlsxwriter
import random
import string
import os

# Function to generate a random filename
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length)) + '.xlsm'

# Create a new workbook
filename = generate_random_filename()
workbook = xlsxwriter.Workbook(os.path.join('/workspace/vba_project', filename))

# Add a worksheet
worksheet = workbook.add_worksheet()

# Create a new VBA module
module = workbook.add_vba_project(os.path.join('/workspace/vba_project', 'SumCells.bas'))

# Add some sample data
worksheet.write('A1', 10)
worksheet.write('A2', 20)
worksheet.write('A3', 30)
worksheet.write('A4', 'Result:')
worksheet.write('B4', '=SumCells(A1:A3)')

# Close the workbook
workbook.close()

print(f"Excel file with VBA module saved as: {filename}")