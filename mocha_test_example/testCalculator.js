// testCalculator.js - Mocha tests for Calculator class

const Calculator = require('./calculator');

describe('Calculator', function() {
  let calculator;
  
  // We'll initialize Chai inside the test suite
  let expect;

  before(async function() {
    // Dynamically import Chai for ESM compatibility
    const chai = await import('chai');
    expect = chai.expect;
  });

  beforeEach(function() {
    calculator = new Calculator();
  });

  describe('add()', function() {
    it('should add two positive numbers correctly', function() {
      const result = calculator.add(3, 4);
      expect(result).to.equal(7);
    });

    it('should add negative numbers correctly', function() {
      const result = calculator.add(-3, -4);
      expect(result).to.equal(-7);
    });

    it('should handle adding zero', function() {
      const result = calculator.add(5, 0);
      expect(result).to.equal(5);
    });
  });

  describe('subtract()', function() {
    it('should subtract two positive numbers correctly', function() {
      const result = calculator.subtract(10, 4);
      expect(result).to.equal(6);
    });

    it('should handle negative results', function() {
      const result = calculator.subtract(4, 10);
      expect(result).to.equal(-6);
    });
  });

  describe('multiply()', function() {
    it('should multiply two positive numbers correctly', function() {
      const result = calculator.multiply(3, 4);
      expect(result).to.equal(12);
    });

    it('should multiply by zero correctly', function() {
      const result = calculator.multiply(100, 0);
      expect(result).to.equal(0);
    });

    it('should handle negative multiplication', function() {
      const result = calculator.multiply(-3, 4);
      expect(result).to.equal(-12);
    });
  });

  describe('divide()', function() {
    it('should divide two positive numbers correctly', function() {
      const result = calculator.divide(8, 4);
      expect(result).to.equal(2);
    });

    it('should handle decimal results', function() {
      const result = calculator.divide(10, 4);
      expect(result).to.equal(2.5);
    });

    it('should throw an error when dividing by zero', function() {
      expect(function() {
        calculator.divide(10, 0);
      }).to.throw('Division by zero is not allowed');
    });
  });
});