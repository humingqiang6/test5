// Import the fibonacci function
const fibonacci = require('./fibonacci_generator');

// Generate and display the first 15 Fibonacci numbers
const n = 15;
const fibSequence = fibonacci(n);

console.log(`First ${n} terms of the Fibonacci sequence:`);
console.log(fibSequence.join(', '));