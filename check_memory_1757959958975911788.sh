#!/bin/bash

echo "===== System Memory Usage Report ====="
echo "Generated on: $(date)"
echo ""

# Get total, used, and free memory in MB
memory_info=$(free -m | awk 'NR==2{printf "Total: %s MB\nUsed: %s MB\nFree: %s MB\n", $2, $3, $4}')
echo "$memory_info"
echo ""

# Get detailed memory information including cache/buffers
echo "Detailed Memory Information:"
free -h
echo ""

# Get memory usage percentage
used_percentage=$(free | awk 'NR==2{printf "%.2f", $3*100/$2 }')
echo "Memory Usage: ${used_percentage}%"

if [ 1 -eq "$(echo "${used_percentage} > 80.0" | awk '{print ($1 > 80)}')" ]; then
    echo "WARNING: Memory usage is critically high!"
else
    echo "Memory usage is within normal limits."
fi

echo ""
echo "===== End of Report ====="
