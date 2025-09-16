# A simple Makefile for a C++ project

# Compiler and flags
CXX = g++
CXXFLAGS = -std=c++17 -Wall -Wextra -g
INCLUDES = -Iinclude

# Directories
SRCDIR = src
INCLUDEDIR = include
TESTDIR = tests
BUILDDIR = build

# Source files
SOURCES = $(wildcard $(SRCDIR)/*.cpp)
OBJECTS = $(SOURCES:$(SRCDIR)/%.cpp=$(BUILDDIR)/%.o)

# Test files
TEST_SOURCES = $(wildcard $(TESTDIR)/*.cpp)
TEST_OBJECTS = $(TEST_SOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/%.o)
TEST_EXECUTABLES = $(TEST_SOURCES:$(TESTDIR)/%.cpp=$(BUILDDIR)/%)

# Main executable
TARGET = $(BUILDDIR)/main

# Default target
all: $(TARGET)

# Create build directory
$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Build object files
$(BUILDDIR)/%.o: $(SRCDIR)/%.cpp | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) -c $< -o $@

# Build main executable
$(TARGET): $(OBJECTS) | $(BUILDDIR)
	$(CXX) $(OBJECTS) -o $@

# Test target
test: $(TEST_EXECUTABLES)
	@for test_exe in $(TEST_EXECUTABLES); do \
		echo "Running $$test_exe..."; \
		./$$test_exe || exit 1; \
	done

# Build test executables
$(BUILDDIR)/%: $(TESTDIR)/%.cpp $(filter-out $(BUILDDIR)/main.o, $(OBJECTS)) | $(BUILDDIR)
	$(CXX) $(CXXFLAGS) $(INCLUDES) $< $(filter-out $(BUILDDIR)/main.o, $(OBJECTS)) -o $@

# Clean target
clean:
	rm -rf $(BUILDDIR)

# Phony targets
.PHONY: all clean test