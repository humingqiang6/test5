#!/bin/bash
# Build script for Math_Operations package and test program

echo "Compiling Math_Operations package..."
gnatmake -c Math_Operations.ads Math_Operations.adb

echo "Compiling and linking test program..."
gnatmake test_math.adb -largs Math_Operations.o

echo "Running test program..."
./test_math

echo "Done."