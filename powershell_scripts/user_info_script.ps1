# Get current user information
# $currentUser = whoami
# $currentUserObj = Get-LocalUser -Name $currentUser

# Display information
Write-Host "Current User Information:"
Write-Host "------------------------"
Write-Host "Username: $env:USER"
Write-Host "Home Directory: $env:HOME"
Write-Host "Hostname: $env:HOSTNAME"
Write-Host "PS Version: $($PSVersionTable.PSVersion)"

# Save to a file with the same base name
$outputFile = "user_info_output.txt"
"Username: $env:USER" | Out-File -FilePath $outputFile
"Home Directory: $env:HOME" | Out-File -FilePath $outputFile -Append
"Hostname: $env:HOSTNAME" | Out-File -FilePath $outputFile -Append
"PS Version: $($PSVersionTable.PSVersion)" | Out-File -FilePath $outputFile -Append
Write-Host "User information also saved to: $outputFile"