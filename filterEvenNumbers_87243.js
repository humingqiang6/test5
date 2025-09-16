// Function to filter even numbers from an array
function filterEvenNumbers(numbers) {
    return numbers.filter(num => num % 2 === 0);
}

// Example usage
const numbersArray = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
const evenNumbers = filterEvenNumbers(numbersArray);

console.log('Original array:', numbersArray);
console.log('Even numbers:', evenNumbers);

// Export the function for use in other files
module.exports = filterEvenNumbers;