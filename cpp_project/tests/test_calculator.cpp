#include <iostream>
#include "Calculator.h"

int main() {
    Calculator calc;
    
    // Test addition
    int result = calc.add(2, 3);
    if (result == 5) {
        std::cout << "Addition test passed!" << std::endl;
    } else {
        std::cout << "Addition test failed!" << std::endl;
        return 1;
    }
    
    // Test subtraction
    result = calc.subtract(5, 3);
    if (result == 2) {
        std::cout << "Subtraction test passed!" << std::endl;
    } else {
        std::cout << "Subtraction test failed!" << std::endl;
        return 1;
    }
    
    return 0;
}