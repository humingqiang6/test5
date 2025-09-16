import random, os, strformat

# Procedure to print multiplication table
proc printMultiplicationTable(size: int) =
  for i in 1..size:
    for j in 1..size:
      stdout.write(fmt"{i*j:4}")
    stdout.write("\n")

# Generate a random filename
randomize()
let filename = fmt"multable_{rand(10000)}.txt"

# Open file and print the table to it
let f = open(filename, fmWrite)
for i in 1..10:
  for j in 1..10:
    f.write(fmt"{i*j:4}")
  f.write("\n")
f.close()

echo "Multiplication table saved to: ", filename