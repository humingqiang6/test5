#!/bin/bash

# Check if directory argument is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 <directory_to_backup>"
    exit 1
fi

# Check if provided argument is a valid directory
if [ ! -d "$1" ]; then
    echo "Error: $1 is not a valid directory"
    exit 1
fi

# Get the directory to backup
SOURCE_DIR="$1"

# Create a timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")

# Create backup directory name
BACKUP_DIR="${SOURCE_DIR}_backup_${TIMESTAMP}"

# Create the backup directory
mkdir -p "$BACKUP_DIR"

# Copy files to backup directory
cp -r "$SOURCE_DIR"/* "$BACKUP_DIR"

# Print success message
echo "Backup of '$SOURCE_DIR' completed successfully at '$BACKUP_DIR'"