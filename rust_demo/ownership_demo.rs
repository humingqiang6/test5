fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32是Copy trait，这里发生了拷贝
    println!("x = {}, y = {}", x, y); // x 仍然可用

    // 2. 堆上的数据移动 (Move)
    let s1 = String::from("hello");
    let s2 = s1; // String不是Copy trait，这里发生了移动，s1失效
    // println!("s1 = {}", s1); // 这行代码会编译错误，因为s1的所有权已移出
    println!("s2 = {}", s2); // s2是新的所有者

    // 3. 克隆 (Deep Copy)
    let s3 = String::from("world");
    let s4 = s3.clone(); // 深拷贝，堆上的数据也被复制
    println!("s3 = {}, s4 = {}", s3, s4); // s3 和 s4 都可用

    // 4. 函数调用与所有权转移
    let s5 = String::from("ownership");
    takes_ownership(s5); // s5的所有权被移动到函数内，此处s5失效
    // println!("s5 = {}", s5); // 这行代码会编译错误

    // 5. 函数返回值与所有权转移
    let s6 = gives_ownership(); // 函数返回值的所有权转移给s6
    println!("s6 = {}", s6);

    // 6. 引用与借用 (References & Borrowing)
    let s7 = String::from("borrowing");
    let len = calculate_length(&s7); // &s7 创建了一个指向s7的引用，但不获取其所有权
    println!("The length of '{}' is {}.", s7, len); // s7 仍然可用

    // 7. 可变引用 (Mutable References)
    let mut s8 = String::from("hello");
    change(&mut s8); // 传递可变引用
    println!("s8 = {}", s8); // s8 的值已被修改

    // 8. 悬垂引用 (Dangling References) - Rust会在编译时阻止
    // let reference_to_nothing = dangle(); // 这会导致编译错误
}

fn takes_ownership(some_string: String) {
    println!("Received and took ownership of: {}", some_string);
    // some_string 在函数结束时被丢弃
}

fn gives_ownership() -> String {
    let some_string = String::from("back to main");
    some_string // 返回值，所有权移出函数
}

fn calculate_length(s: &String) -> usize { // s 是一个String的引用
    s.len()
    // s 在这里离开作用域，但由于它不拥有所有权，所以不会发生任何事
}

fn change(some_string: &mut String) { // some_string 是一个可变引用
    some_string.push_str(", world");
    // 通过可变引用修改数据
}