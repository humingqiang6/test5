// F# Program to Process a List of Numbers
// This program calculates the sum and average of a predefined list.

let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

let sum = List.sum numbers
let average = (float sum) / (float (List.length numbers))

printfn "Numbers: %A" numbers
printfn "Sum: %d" sum
printfn "Average: %f" average