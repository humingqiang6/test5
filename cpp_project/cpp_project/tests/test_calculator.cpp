#include <iostream>
#include "calculator.h"

int main() {
    Calculator calc;
    
    // Test add function
    int result1 = calc.add(2, 3);
    if (result1 == 5) {
        std::cout << "Test add(2, 3): PASSED" << std::endl;
    } else {
        std::cout << "Test add(2, 3): FAILED" << std::endl;
        return 1;
    }
    
    // Test multiply function
    int result2 = calc.multiply(4, 5);
    if (result2 == 20) {
        std::cout << "Test multiply(4, 5): PASSED" << std::endl;
    } else {
        std::cout << "Test multiply(4, 5): FAILED" << std::endl;
        return 1;
    }
    
    std::cout << "All tests passed!" << std::endl;
    return 0;
}