case class Point(x: Double, y: Double)

object Point {
  def main(args: Array[String]): Unit = {
    val p1 = Point(3.0, 4.0)
    val p2 = Point(0.0, 0.0)

    println(s"Point 1: $p1")
    println(s"Point 2: $p2")
  }
}