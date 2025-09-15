// Function to generate Fibonacci sequence up to n terms
function fibonacci(n) {
  if (n <= 0) {
    console.log("Please enter a positive integer");
    return;
  }
  
  let fibSequence = [];
  
  if (n >= 1) {
    fibSequence.push(0);
  }
  
  if (n >= 2) {
    fibSequence.push(1);
  }
  
  for (let i = 2; i < n; i++) {
    fibSequence.push(fibSequence[i - 1] + fibSequence[i - 2]);
  }
  
  return fibSequence;
}

// Example usage:
// Generate first 10 Fibonacci numbers
const terms = 10;
console.log(`First ${terms} terms of Fibonacci sequence:`);
console.log(fibonacci(terms));

// Generate first 15 Fibonacci numbers
const moreTerms = 15;
console.log(`First ${moreTerms} terms of Fibonacci sequence:`);
console.log(fibonacci(moreTerms));