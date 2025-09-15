# Get current user information
$currentUser = whoami
$computerName = $env:COMPUTERNAME

Write-Output "Current User: $currentUser"
Write-Output "Computer Name: $computerName"