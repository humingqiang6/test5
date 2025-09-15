public class CalculatorTest {
    
    public static void main(String[] args) {
        Calculator calculator = new Calculator();
        boolean allTestsPassed = true;
        
        // Test positive numbers
        if (calculator.add(2, 3) != 5) {
            System.out.println("FAIL: testAddPositiveNumbers");
            allTestsPassed = false;
        } else {
            System.out.println("PASS: testAddPositiveNumbers");
        }
        
        // Test negative numbers
        if (calculator.add(-2, -3) != -5) {
            System.out.println("FAIL: testAddNegativeNumbers");
            allTestsPassed = false;
        } else {
            System.out.println("PASS: testAddNegativeNumbers");
        }
        
        // Test positive and negative
        if (calculator.add(3, -2) != 1) {
            System.out.println("FAIL: testAddPositiveAndNegative");
            allTestsPassed = false;
        } else {
            System.out.println("PASS: testAddPositiveAndNegative");
        }
        
        // Test with zero
        if (calculator.add(7, 0) != 7 || calculator.add(0, 7) != 7) {
            System.out.println("FAIL: testAddWithZero");
            allTestsPassed = false;
        } else {
            System.out.println("PASS: testAddWithZero");
        }
        
        if (allTestsPassed) {
            System.out.println("All tests passed!");
        } else {
            System.out.println("Some tests failed!");
        }
    }
}