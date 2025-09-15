# VBA Sum Function for Excel

This package contains a VBA function that allows you to calculate the sum of cells in Excel with more flexibility than the built-in SUM function.

## Contents:
- SumCells.bas: VBA module with the SumCells function
- README.txt: This file with instructions

## Installation Instructions:
1. Open Excel
2. Press Alt + F11 to open the VBA editor
3. Insert a new module (Insert > Module)
4. Copy and paste the code from SumCells.bas into the module
5. Close the VBA editor

## Usage:
In any cell, you can now use the function:
=SumCells(A1:A10)

This will calculate the sum of all numeric values in the range A1:A10.

## Function Details:
The SumCells function iterates through each cell in the provided range and adds the value to a total if it's numeric. This can be useful when you want to sum only numeric values in a range that might contain text or other non-numeric data.