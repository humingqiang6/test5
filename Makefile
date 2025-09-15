# Simple Makefile for C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g

# Directories
SRCDIR = src
TESTDIR = tests
BUILDDIR = build

# Executables
APP = $(BUILDDIR)/main
TEST = $(BUILDDIR)/test_runner

# Default target
all: build

# Build the main application
build: $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(SRCDIR)/main.cpp -o $(APP)

# Build and run tests
test: $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(TESTDIR)/test_main.cpp -o $(TEST)
	./$(TEST)

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Clean build artifacts
clean:
	rm -rf $(BUILDDIR)

# Phony targets
.PHONY: all build test clean