Sub FormatExcelSheet()
    ' This macro formats an Excel sheet with common formatting options
    
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Format the header row
    With ws.Range("A1:E1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200)
        .Borders.LineStyle = xlContinuous
    End With
    
    ' Auto-fit columns
    ws.Columns("A:E").AutoFit
    
    ' Add borders to all cells in the used range
    ws.UsedRange.Borders.LineStyle = xlContinuous
    ws.UsedRange.Borders.Weight = xlThin
    
    ' Center align all cells
    ws.UsedRange.HorizontalAlignment = xlCenter
    
    ' Add a title in cell A1 (assuming data starts from row 2)
    ws.Range("A1").Value = "Formatted Data Report"
    ws.Range("A1:E1").Merge
    ws.Range("A1").Font.Bold = True
    ws.Range("A1").Font.Size = 14
    ws.Range("A1").HorizontalAlignment = xlCenter
    
    MsgBox "Sheet formatting complete!"
End Sub