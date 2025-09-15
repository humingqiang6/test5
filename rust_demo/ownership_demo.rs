fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32是Copy trait，这里是拷贝
    println!("x = {}, y = {}", x, y); // x 仍然可以使用

    // 2. 堆上的数据移动
    let s1 = String::from("hello");
    let s2 = s1; // String不是Copy trait，这里是移动
    // println!("s1 = {}", s1); // 这行代码会编译错误，因为s1的所有权已经移动给了s2
    println!("s2 = {}", s2); // 只有s2可以使用

    // 3. 克隆（深拷贝）
    let s3 = String::from("world");
    let s4 = s3.clone(); // 显式克隆，会在堆上创建一份新的数据副本
    println!("s3 = {}, s4 = {}", s3, s4); // s3和s4都可以使用

    // 4. 函数调用与所有权
    let s5 = String::from("function");
    takes_ownership(s5); // s5的所有权被移动到函数内部
    // println!("s5 = {}", s5); // 这里不能再使用s5

    let x1 = 5;
    makes_copy(x1); // i32是Copy的，所以这里是拷贝
    println!("x1 is still usable: {}", x1); // x1仍然可以使用

    // 5. 函数返回值与作用域
    let s6 = gives_ownership(); // s6获得了函数返回值的所有权
    println!("s6 = {}", s6);

    let s7 = String::from("take_and_give_back");
    let s8 = takes_and_gives_back(s7); // s7的所有权移动到函数，然后函数返回值的所有权移动到s8
    println!("s8 = {}", s8);
    // s7在此处已失效
}

fn takes_ownership(some_string: String) {
    println!("Inside function, received: {}", some_string);
    // some_string在这里离开作用域，调用drop方法，内存被释放
}

fn makes_copy(some_integer: i32) {
    println!("Inside function, received: {}", some_integer);
    // some_integer在这里离开作用域，但是i32是Copy的，所以没有特殊操作
}

fn gives_ownership() -> String {
    let some_string = String::from("returned from function");
    some_string // 返回值，所有权移动给调用方
}

fn takes_and_gives_back(a_string: String) -> String {
    a_string // 所有权移动进来，然后又移动出去
}