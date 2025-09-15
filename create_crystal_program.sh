#!/bin/bash

# Generate a random filename with .cr extension
RANDOM_FILENAME="/workspace/$(openssl rand -hex 8).cr"

# Create the Crystal program
cat > "$RANDOM_FILENAME" << 'EOF'
# This program outputs the current time in Crystal
puts Time.local
EOF

echo "Crystal program saved to: $RANDOM_FILENAME"

# Try to run it if Crystal is available
if command -v crystal &> /dev/null; then
    echo "Crystal is installed. Attempting to run the program:"
    crystal run "$RANDOM_FILENAME"
else
    echo "Crystal is not installed or not in PATH. Program saved to $RANDOM_FILENAME"
fi