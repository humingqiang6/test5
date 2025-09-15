' VBA Function to calculate sum of cells
Function SumCells(rng As Range) As Double
    Dim cell As Range
    Dim total As Double
    
    total = 0
    For Each cell In rng
        If IsNumeric(cell.Value) Then
            total = total + cell.Value
        End If
    Next cell
    
    SumCells = total
End Function

' Example usage:
' =SumCells(A1:A10)

' Instructions:
' 1. Open Excel
' 2. Press Alt + F11 to open the VBA editor
' 3. Insert a new module (Insert > Module)
' 4. Copy and paste this code into the module
' 5. Close the VBA editor
' 6. Use the function in Excel with =SumCells(range)