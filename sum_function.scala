// Функция Scala для суммирования списка чисел
def sumNumbers(numbers: List[Double]): Double = {
  numbers.sum
}

// Пример использования
val numberList = List(1.0, 2.5, 3.7, 4.2, 5.1)
val result = sumNumbers(numberList)
println(s"Сумма чисел $numberList равна $result")