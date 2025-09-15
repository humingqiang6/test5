// User structure definition
use std::fmt;

#[derive(Debug)]
struct User {
    name: String,
    age: u32,
}

impl User {
    fn new(name: String, age: u32) -> User {
        User { name, age }
    }
    
    fn get_name(&self) -> &String {
        &self.name
    }
    
    fn get_age(&self) -> u32 {
        self.age
    }
    
    fn set_name(&mut self, name: String) {
        self.name = name;
    }
    
    fn set_age(&mut self, age: u32) {
        self.age = age;
    }
}

impl fmt::Display for User {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "User {{ name: {}, age: {} }}", self.name, self.age)
    }
}

fn main() {
    let user = User::new("Alice".to_string(), 30);
    println!("{}", user);
    println!("{:?}", user);
}