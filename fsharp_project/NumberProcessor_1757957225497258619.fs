// F# Program to Process a List of Numbers
// This program filters even numbers from a list and squares them

open System

// Define the input list
let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

// Function to check if a number is even
let isEven n = n % 2 = 0

// Function to square a number
let square n = n * n

// Process the list: filter even numbers and square them
let processedNumbers = 
    numbers
    |> List.filter isEven
    |> List.map square

// Print the results
printfn "Original numbers: %A" numbers
printfn "Processed numbers (even numbers squared): %A" processedNumbers

// Keep console open (optional)
printfn "Press any key to exit..."
Console.ReadKey() |> ignore