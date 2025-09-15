// calculator.test.js - Mocha tests for calculator.js

const { add, subtract, multiply, divide } = require('../calculator');
const assert = require('assert');

describe('Calculator Functions', function() {
  describe('add()', function() {
    it('should add two positive numbers correctly', function() {
      assert.strictEqual(add(2, 3), 5);
    });

    it('should add negative and positive numbers correctly', function() {
      assert.strictEqual(add(-2, 3), 1);
    });
  });

  describe('subtract()', function() {
    it('should subtract two numbers correctly', function() {
      assert.strictEqual(subtract(5, 3), 2);
    });

    it('should handle negative results', function() {
      assert.strictEqual(subtract(3, 5), -2);
    });
  });

  describe('multiply()', function() {
    it('should multiply two positive numbers correctly', function() {
      assert.strictEqual(multiply(3, 4), 12);
    });

    it('should multiply with zero correctly', function() {
      assert.strictEqual(multiply(5, 0), 0);
    });
  });

  describe('divide()', function() {
    it('should divide two numbers correctly', function() {
      assert.strictEqual(divide(8, 2), 4);
    });

    it('should throw an error when dividing by zero', function() {
      assert.throws(() => divide(5, 0), Error, "Division by zero is not allowed");
    });
  });
});