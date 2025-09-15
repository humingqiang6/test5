# PowerShell script to get current user information
# This script will be saved with a random name

# Get the current username
$currentUser = $env:USERNAME
if (-not $currentUser) {
    # Fallback for non-Windows or if USERNAME is not set
    $currentUser = & whoami
}

# Get the computer name
$computerName = $env:COMPUTERNAME
if (-not $computerName) {
    # Fallback for non-Windows or if COMPUTERNAME is not set
    $computerName = & hostname
}

# Get the user domain (workgroup or Active Directory domain)
$userDomain = $env:USERDOMAIN
# Note: USERDOMAIN might not always be available on non-domain-joined systems

# Display the information
Write-Output "Current User: $currentUser"
Write-Output "Computer Name: $computerName"
if ($userDomain) {
    Write-Output "User Domain: $userDomain"
} else {
    Write-Output "User Domain: Not available (likely a workgroup or non-domain system)"
}

# Export the information to a text file in the same directory as the script
$scriptPath = $MyInvocation.MyCommand.Path
$scriptDir = Split-Path -Parent $scriptPath
$outputFile = Join-Path -Path $scriptDir -ChildPath "user_info_output.txt"

$infoObject = [PSCustomObject]@{
    CurrentUser = $currentUser
    ComputerName = $computerName
    UserDomain = $userDomain
}

$infoObject | Export-Csv -Path $outputFile -NoTypeInformation
Write-Output "User information has been exported to: $outputFile"