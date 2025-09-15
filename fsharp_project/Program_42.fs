// Program.fs
// Программа для обработки списка чисел на F#

// Функция для обработки списка чисел
// Фильтрует четные числа и возводит их в квадрат
let processNumbers (numbers: int list) : int list =
    numbers
    |> List.filter (fun x -> x % 2 = 0)  // Оставляем только четные числа
    |> List.map (fun x -> x * x)         // Возводим каждое число в квадрат

// Основная функция
[<EntryPoint>]
let main argv =
    // Исходный список чисел
    let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]
    
    // Обрабатываем список
    let processedNumbers = processNumbers numbers
    
    // Выводим результаты
    printfn "Исходный список: %A" numbers
    printfn "Обработанный список (четные числа в квадрате): %A" processedNumbers
    
    0 // Возвращаем код завершения