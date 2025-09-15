// Define a struct for User
pub struct User {
    pub name: String,
    pub age: u32,
}

impl User {
    // Constructor function
    pub fn new(name: String, age: u32) -> User {
        User { name, age }
    }
}