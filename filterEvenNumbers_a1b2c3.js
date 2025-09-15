// This function filters even numbers from an array
function filterEvenNumbers(numbers) {
  return numbers.filter(num => num % 2 === 0);
}

// Example usage
const myArray = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const evenNumbers = filterEvenNumbers(myArray);

console.log('Original array:', myArray);
console.log('Even numbers:', evenNumbers);