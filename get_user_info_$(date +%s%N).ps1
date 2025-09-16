# PowerShell script to get current user information
# Note: This script is designed for Windows PowerShell or PowerShell Core (pwsh)
# It may not work in a standard bash shell on Linux/macOS

# Get the current user object
$currentUser = Get-LocalUser -Name $env:USERNAME

# Display the user information
$currentUser

# Optionally, save the information to a file
# $currentUser | Out-File -FilePath "current_user_info.txt"