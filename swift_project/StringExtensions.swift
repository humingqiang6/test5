import Foundation

extension String {
    /// 反转字符串
    /// - Returns: 反转后的新字符串
    func reversedString() -> String {
        return String(self.reversed())
    }
}

// 使用示例
let originalString = "Hello, Swift!"
let reversedString = originalString.reversedString()
print("Original: \(originalString)")
print("Reversed: \(reversedString)")