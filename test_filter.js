// Test file for filterEvenNumbers function
const filterEvenNumbers = require('./filterEvenNumbers_87243.js');

// Test cases
console.log('Test 1:');
console.log(filterEvenNumbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]));

console.log('\nTest 2:');
console.log(filterEvenNumbers([11, 13, 15, 17]));

console.log('\nTest 3:');
console.log(filterEvenNumbers([2, 4, 6, 8]));

console.log('\nTest 4:');
console.log(filterEvenNumbers([-2, -1, 0, 1, 2]));