-- Test program for Math_Operations package
with Math_Operations;
with Ada.Text_IO; use Ada.Text_IO;

procedure Test_Math is
   Result_Int : Integer;
   Result_Float : Float;
   Result_Nat : Natural;
begin
   -- Test addition
   Result_Int := Math_Operations.Add(5, 3);
   Put_Line("5 + 3 = " & Integer'Image(Result_Int));
   
   -- Test subtraction
   Result_Int := Math_Operations.Subtract(10, 4);
   Put_Line("10 - 4 = " & Integer'Image(Result_Int));
   
   -- Test multiplication
   Result_Int := Math_Operations.Multiply(6, 7);
   Put_Line("6 * 7 = " & Integer'Image(Result_Int));
   
   -- Test division
   Result_Float := Math_Operations.Divide(15, 3);
   Put_Line("15 / 3 = " & Float'Image(Result_Float));
   
   -- Test factorial
   Result_Nat := Math_Operations.Factorial(5);
   Put_Line("5! = " & Natural'Image(Result_Nat));
   
exception
   when others =>
      Put_Line("An error occurred during calculation.");
end Test_Math;