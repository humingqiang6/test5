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
    
    ' Add alternating row colors
    Dim lastRow As Long
    lastRow = ws.Cells(ws.Rows.Count, "A").End(xlUp).Row
    
    Dim i As Long
    For i = 2 To lastRow
        If i Mod 2 = 0 Then
            ws.Rows(i).Interior.Color = RGB(240, 240, 240)
        Else
            ws.Rows(i).Interior.Color = RGB(255, 255, 255)
        End If
    Next i
    
    ' Add borders to all cells with data
    ws.Range("A1:E" & lastRow).Borders.LineStyle = xlContinuous
    
    ' Center align all data
    ws.Range("A1:E" & lastRow).HorizontalAlignment = xlCenter
    
    MsgBox "Sheet formatting complete!"
End Sub