fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32 实现了 Copy trait，这里是拷贝
    println!("x = {}, y = {}", x, y); // x 仍然可以使用

    // 2. 堆上的数据移动
    let s1 = String::from("hello");
    let s2 = s1; // String 没有实现 Copy，这里是移动（所有权转移）
    // println!("{}", s1); // 这行代码会编译错误，因为 s1 的所有权已经移走了
    println!("s2 = {}", s2); // s2 现在拥有所有权

    // 3. 克隆（深拷贝）
    let s3 = String::from("world");
    let s4 = s3.clone(); // 显式克隆，产生数据的深拷贝
    println!("s3 = {}, s4 = {}", s3, s4); // s3 和 s4 都可以使用

    // 4. 函数调用与所有权
    let s = String::from("function call");
    takes_ownership(s); // s 的值被移入函数，所有权转移
    // println!("{}", s); // 这里 s 不再有效，会编译错误

    let x = 5;
    makes_copy(x); // i32 被拷贝进函数
    println!("x is still usable: {}", x); // x 仍然可以使用

    // 5. 函数返回值与作用域
    let s5 = gives_ownership(); // gives_ownership 将返回值移出给 s5
    let s6 = String::from("hello");
    let s7 = takes_and_gives_back(s6); // s6 被移入函数，函数返回值再移出给 s7
    println!("s5: {}, s7: {}", s5, s7);
} // s5, s7 在这里超出作用域并调用 `drop`，内存被释放。
  // s6 作用域在 earlier 调用中就结束了。

fn takes_ownership(some_string: String) { // some_string 进入作用域
    println!("{}", some_string);
} // some_string 在这里超出作用域，`drop` 被调用，内存被释放。

fn makes_copy(some_integer: i32) { // some_integer 进入作用域
    println!("{}", some_integer);
} // some_integer 在这里超出作用域，但 i32 实现了 Drop trait，所以什么都不发生。

fn gives_ownership() -> String {
    let some_string = String::from("yours"); // some_string 进入作用域
    some_string // 返回 some_string 并移出给调用的函数
}

fn takes_and_gives_back(a_string: String) -> String { // a_string 进入作用域
    a_string // 返回 a_string 并移出给调用的函数
}