#!/bin/bash

# Disk usage alert script
# Checks if disk usage exceeds 80% and sends an alert

# Get disk usage percentage (using / partition as example)
USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage exceeds 80%
if [ "$USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds the 80% threshold!"
    # Here you could add code to send an email or other notification
    # For now, we'll just output to stderr
    echo "Alert: Disk usage critical!" >&2
    exit 1
else
    echo "Disk usage is at ${USAGE}%. All good."
    exit 0
fi