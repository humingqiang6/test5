import openpyxl
from openpyxl.workbook.defined_name import DefinedName
import uuid
import os

# Load the VBA macro code
with open('/workspace/format_sheet_macro.vba', 'r') as f:
    macro_code = f.read()

# Create a new workbook
wb = openpyxl.Workbook()
ws = wb.active

# Add some sample data
ws['A1'] = 'Product'
ws['B1'] = 'Quantity'
ws['C1'] = 'Price'
ws['D1'] = 'Total'

for i in range(2, 101):
    ws[f'A{i}'] = f'Product {i}'
    ws[f'B{i}'] = i * 2
    ws[f'C{i}'] = i * 1.5
    ws[f'D{i}'] = f'=B{i}*C{i}'

# Save the workbook temporarily
temp_filename = f'/workspace/temp_{uuid.uuid4().hex}.xlsx'
wb.save(temp_filename)

# Re-open the workbook to add VBA
wb = openpyxl.load_workbook(temp_filename, keep_vba=True)

# Add the macro
# Note: openpyxl has limited VBA support. For full VBA support, we would need to use win32com or similar.
# As a workaround, we'll save the macro in a separate file and provide instructions.

# Generate a random filename for the final output
final_filename = f'/workspace/formatted_sheet_macro_{uuid.uuid4().hex}.xlsm'

# Since openpyxl cannot directly add VBA macros, we'll create a .bas file with the macro code
bas_filename = final_filename.replace('.xlsm', '.bas')
with open(bas_filename, 'w') as f:
    f.write(macro_code)

# For now, we'll save the workbook without the macro and provide the macro code in a separate .bas file.
# In a Windows environment with Excel, the user could import the .bas file.
wb.save(final_filename.replace('.xlsm', '.xlsx'))

# Clean up the temporary file
os.remove(temp_filename)

print(f"Excel file saved as {final_filename.replace('.xlsm', '.xlsx')}")
print(f"VBA macro code saved as {bas_filename}")
print("To use the macro in Excel:")
print("1. Open the Excel file.")
print("2. Press Alt + F11 to open the VBA editor.")
print("3. Go to File -> Import File and select the .bas file.")
print("4. Run the 'FormatExcelSheet' macro.")