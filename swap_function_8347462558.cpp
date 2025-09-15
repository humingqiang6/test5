#include <iostream>
#include <string>

// C++模板函数用于交换两个变量的值
template<typename T>
void swapValues(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

// 特化版本用于交换指针
template<typename T>
void swapValues(T*& a, T*& b) {
    T* temp = a;
    a = b;
    b = temp;
}

int main() {
    // 测试整数交换
    int x = 10, y = 20;
    std::cout << "交换前: x = " << x << ", y = " << y << std::endl;
    swapValues(x, y);
    std::cout << "交换后: x = " << x << ", y = " << y << std::endl;

    // 测试字符串交换
    std::string str1 = "Hello", str2 = "World";
    std::cout << "交换前: str1 = " << str1 << ", str2 = " << str2 << std::endl;
    swapValues(str1, str2);
    std::cout << "交换后: str1 = " << str1 << ", str2 = " << str2 << std::endl;

    // 测试双精度浮点数交换
    double d1 = 3.14, d2 = 2.71;
    std::cout << "交换前: d1 = " << d1 << ", d2 = " << d2 << std::endl;
    swapValues(d1, d2);
    std::cout << "交换后: d1 = " << d1 << ", d2 = " << d2 << std::endl;

    return 0;
}