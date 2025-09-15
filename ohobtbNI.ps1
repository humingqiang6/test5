# PowerShell Script to Get Current User Information
# This script was generated on $(date)

# Note: This script is intended for PowerShell, but we are using bash commands to simulate the process.

# Get the current user
$currentUser = whoami
Write-Output "Current User: $currentUser"

# Get the home directory
$homeDir = $env:HOME
Write-Output "Home Directory: $homeDir"