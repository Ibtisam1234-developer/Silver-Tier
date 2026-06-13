$config = Get-Content -Raw "Vault/schedule_config.json" | ConvertFrom-Json

foreach ($task in $config.tasks) {
    $command = "powershell -Command `"$($task.command)`""
    $trigger = ""
    if ($task.time) {
        $trigger = "/SC DAILY /ST $($task.time)"
    } else {
        $trigger = "/SC MINUTE /MO $($task.interval_minutes)"
    }

    $cmd = "schtasks /create /tn `"$($task.name)`" /tr `"$command`" $trigger /f"
    Write-Host "Registering: $cmd"
    Invoke-Expression $cmd
}
