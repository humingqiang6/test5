-- Factorial implementation in Haskell
-- File: factorial.hs

-- Simple recursive implementation
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)

-- Tail-recursive implementation for better performance
factorialTR :: Integer -> Integer
factorialTR n = facHelper n 1
  where
    facHelper 0 acc = acc
    facHelper x acc = facHelper (x - 1) (x * acc)

-- Example usage:
-- factorial 5
-- factorialTR 10