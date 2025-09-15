Sub FormatExcelSheet()
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Format the header row
    With ws.Range("A1:D1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200)
        .Borders.LineStyle = xlContinuous
    End With
    
    ' Format the data rows
    With ws.Range("A2:D100")
        .Font.Size = 10
        .Borders.LineStyle = xlDot
    End With
    
    ' Auto-fit columns
    ws.Columns("A:D").AutoFit
    
    ' Add a title
    ws.Range("A1").Value = "Product"
    ws.Range("B1").Value = "Quantity"
    ws.Range("C1").Value = "Price"
    ws.Range("D1").Value = "Total"
    
    MsgBox "Sheet formatted successfully!"
End Sub