fn main() {
    // 1. 栈上的数据拷贝
    let x = 5;
    let y = x; // i32 实现了 Copy trait，这里发生了拷贝
    println!("x = {}, y = {}", x, y); // x 仍然可以使用

    // 2. 堆上的数据移动 (Move)
    let s1 = String::from("hello");
    let s2 = s1; // String 没有实现 Copy，这里发生了所有权的转移
    // println!("{}", s1); // 这行代码会编译错误，因为 s1 的所有权已经转移给了 s2
    println!("s2 = {}", s2); // 只有 s2 可以使用

    // 3. 克隆 (Clone)
    let s3 = String::from("world");
    let s4 = s3.clone(); // 显式克隆，会在堆上创建一份数据的副本
    println!("s3 = {}, s4 = {}", s3, s4); // s3 和 s4 都可以使用

    // 4. 函数调用与所有权
    let s5 = String::from("function");
    takes_ownership(s5); // s5 的所有权被移动到函数内部
    // println!("{}", s5); // 这里会编译错误，因为 s5 不再有效

    let i = 10;
    makes_copy(i); // i 是拷贝进函数的
    println!("i is still usable: {}", i); // i 仍然可以使用

    // 5. 函数返回值与作用域
    let s6 = gives_ownership(); // s6 获得了函数返回值的所有权
    println!("s6 = {}", s6);

    let s7 = String::from("original");
    let s8 = takes_and_gives_back(s7); // s7 的所有权移动到函数，然后函数返回值的所有权移动到 s8
    // s7 不再有效
    println!("s8 = {}", s8);

    // 6. 引用 (Reference) 和 借用 (Borrowing)
    let s9 = String::from("borrowing");
    let len = calculate_length(&s9); // 传递 s9 的引用，不转移所有权
    println!("The length of '{}' is {}.", s9, len); // s9 仍然有效

    // 6.1 可变引用 (Mutable Reference)
    let mut s10 = String::from("mutable");
    change(&mut s10); // 传递可变引用
    println!("s10 after change: {}", s10);

    // 6.2 悬垂引用 (Dangling Reference) - Rust 在编译期会阻止
    // let dangling_ref = dangle(); // 这个函数如果返回引用会导致悬垂，编译不通过
}

// 此函数获取了传入 String 的所有权
fn takes_ownership(some_string: String) {
    println!("Inside takes_ownership: {}", some_string);
} // some_string 在这里离开作用域并调用 `drop` 方法，占用的内存被释放

// 此函数获取了传入 i32 的拷贝
fn makes_copy(some_integer: i32) {
    println!("Inside makes_copy: {}", some_integer);
} // some_integer 在这里离开作用域，因为它是一个标量类型，没有特殊操作

// 此函数将所有权转移给调用者
fn gives_ownership() -> String {
    let some_string = String::from("yours");
    some_string // 返回值转移所有权
}

// 此函数获取所有权并再转移回所有权
fn takes_and_gives_back(a_string: String) -> String {
    a_string // 返回值转移所有权
}

// 此函数借用一个 String，不获取所有权
fn calculate_length(s: &String) -> usize {
    s.len()
} // s 在这里离开作用域，但由于它没有所有权，不会发生任何事

// 此函数修改借用的内容，需要可变引用
fn change(s: &mut String) {
    s.push_str(" was changed");
}