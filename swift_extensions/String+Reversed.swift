import Foundation

// Extension to add a method for reversing a String
extension String {
    /// Returns a new string with the characters in reverse order.
    func reversed() -> String {
        return String(self.reversed())
    }
}