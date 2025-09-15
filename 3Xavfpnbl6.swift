import Foundation

struct Point {
    var x: Double
    var y: Double
    
    init(x: Double, y: Double) {
        self.x = x
        self.y = y
    }
    
    // Function to calculate distance from origin
    func distanceFromOrigin() -> Double {
        return sqrt(x * x + y * y)
    }
    
    // Function to calculate distance to another point
    func distance(to otherPoint: Point) -> Double {
        let deltaX = x - otherPoint.x
        let deltaY = y - otherPoint.y
        return sqrt(deltaX * deltaX + deltaY * deltaY)
    }
}