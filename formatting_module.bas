Attribute VB_Name = "FormattingModule"
Option Explicit

Sub FormatSheet()
    Dim ws As Worksheet
    Set ws = ActiveSheet
    
    ' Set a header row
    With ws.Range("A1:D1")
        .Value = Array("Name", "Age", "City", "Score")
        .Font.Bold = True
        .Interior.Color = RGB(200, 200, 200)
        .HorizontalAlignment = xlCenter
    End With
    
    ' Add some sample data
    ws.Range("A2:D5").Value = Array( _
        Array("Alice", 30, "New York", 88), _
        Array("Bob", 25, "Los Angeles", 92), _
        Array("Charlie", 35, "Chicago", 75), _
        Array("Diana", 28, "Houston", 95) _
    )
    
    ' Auto-fit columns
    ws.Columns("A:D").AutoFit
    
    ' Format data range with borders
    With ws.Range("A1:D5")
        .Borders.LineStyle = xlContinuous
        .Borders.Weight = xlThin
    End With
    
    ' Highlight high scores
    Dim scoreCell As Range
    For Each scoreCell In ws.Range("D2:D5")
        If scoreCell.Value > 90 Then
            scoreCell.Interior.Color = RGB(144, 238, 144) ' Light green
        End If
    Next scoreCell
    
    MsgBox "Sheet formatted successfully!"
End Sub