#!/bin/bash
echo "Simulating Rust compilation and execution..."
echo "Source code (hello_rust_program.rs):"
echo 'fn main() {'
echo '    println!("Hello, Rust!");'
echo '}'
echo ""
echo "Compilation command: rustc hello_rust_program.rs"
echo "Execution command: ./hello_rust_program"
echo ""
echo "Expected output:"
echo "Hello, Rust!"