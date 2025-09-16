fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32是Copy trait，这里是拷贝
    println!("x = {}, y = {}", x, y); // x 仍然可用

    // 2. 堆上的数据移动
    let s1 = String::from("hello");
    let s2 = s1; // String不是Copy trait，这里是移动(move)
    // println!("s1 = {}", s1); // 这行代码会编译错误，因为s1的所有权已经移动给了s2
    println!("s2 = {}", s2); // 只有s2可以使用

    // 3. 克隆 (Clone)
    let s3 = String::from("world");
    let s4 = s3.clone(); // 深拷贝，堆上的数据也被复制
    println!("s3 = {}, s4 = {}", s3, s4); // s3 和 s4 都可以使用

    // 4. 函数调用与所有权
    let s5 = String::from("function");
    takes_ownership(s5); // s5的所有权被移动到函数内部
    // println!("s5 = {}", s5); // 这里会编译错误

    let x2 = 10;
    makes_copy(x2); // x2是拷贝到函数里的
    println!("x2 = {} (still valid after function call)", x2); // x2 仍然可用

    // 5. 函数返回值与作用域
    let s6 = gives_ownership(); // 函数返回值的所有权转移给s6
    println!("s6 = {}", s6);

    let s7 = String::from("take_and_give_back");
    let s8 = takes_and_gives_back(s7); // s7移动到函数，函数返回值再移动到s8
    println!("s8 = {}", s8);
    // s7 已经不再有效
}

fn takes_ownership(some_string: String) {
    println!("Inside function: {}", some_string);
    // some_string 在这里离开作用域并调用 `drop` 方法
}

fn makes_copy(some_integer: i32) {
    println!("Inside function (copy): {}", some_integer);
    // some_integer 在这里离开作用域，但不会发生任何特殊事
}

fn gives_ownership() -> String {
    let some_string = String::from("returned from function");
    some_string // 返回值所有权被移动给调用者
}

fn takes_and_gives_back(a_string: String) -> String {
    a_string // 所有权被移动进来，然后又移动出去
}