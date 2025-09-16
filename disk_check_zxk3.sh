#!/bin/bash

# Script to check disk usage and alert if over 80%
# Author: Assistant
# Date: 2023

# Get disk usage percentage (using / as the root filesystem)
USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage is over 80%
if [ "$USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds the 80% threshold!"
    echo "Consider freeing up some disk space."
    exit 1
else
    echo "Disk usage is at ${USAGE}%. All good!"
    exit 0
fi