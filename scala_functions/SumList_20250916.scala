object SumListFunction {
  def sumList(numbers: List[Double]): Double = {
    numbers.sum
  }

  def main(args: Array[String]): Unit = {
    val exampleList = List(1.0, 2.5, 3.7, 4.2, 5.1)
    val result = sumList(exampleList)
    println(s"Сумма элементов списка $exampleList равна $result")
  }
}