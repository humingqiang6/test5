#!/bin/bash
# Generate a random filename with .lua extension
RANDOM_NAME=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 10 | head -n 1).lua

# Copy the addition.lua file to the new random name
cp /workspace/addition.lua "/workspace/$RANDOM_NAME"

echo "Created Lua file with random name: $RANDOM_NAME"