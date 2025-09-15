Sub FormatExcelSheet()
    ' This macro formats the active Excel sheet
    
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Format headers
    With ws.Range("A1:D1")
        .Font.Bold = True
        .Font.Size = 12
        .Interior.Color = RGB(200, 200, 200)
        .Borders.LineStyle = xlContinuous
    End With
    
    ' Auto-fit columns
    ws.Columns("A:D").AutoFit
    
    ' Format data range
    With ws.Range("A2:D100")
        .Borders.LineStyle = xlContinuous
        .Borders.Weight = xlThin
    End With
    
    ' Add a title
    ws.Range("A1").Value = "Formatted Data"
    
    MsgBox "Sheet formatting complete!"
End Sub