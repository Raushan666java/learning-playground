# Learning Stats Calculator
# Run: powershell -File tracker/stats.ps1
# Scans journals/ and tracker/ to auto-generate progress stats

$playground = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$journals = Get-ChildItem -Path "$playground\journals" -Filter "*.md" | Sort-Object Name
$trackerPath = "$playground\tracker\progress-tracker.md"

# Count journal entries
$totalDays = $journals.Count
$activeDays = 0
$totalHours = 0

foreach ($j in $journals) {
    $content = Get-Content $j.FullName -Raw
    if ($content -match "## Morning") { $activeDays++ }
    if ($content -match "Hours Studied") {
        $totalHours += [regex]::Match($content, "Hours Studied.*?(\d+)").Groups[1].Value
    }
}

# Count completed chapters from progress-tracker
$trackerContent = if (Test-Path $trackerPath) { Get-Content $trackerPath -Raw } else { "" }
$completedChapters = [regex]::Matches($trackerContent, '- \[x\]').Count
$totalChapters = 224
$pctComplete = if ($totalChapters -gt 0) { [math]::Round($completedChapters / $totalChapters * 100, 1) } else { 0 }

# Count DSA problems solved (non-empty entries in DSA progress table)
$dsaSolved = [regex]::Matches($trackerContent, '\| .+ \| \d+ \|').Count

# Streak calculation
$streak = 0
if ($journals.Count -gt 0) {
    $lastDate = Get-Date
    for ($i = $journals.Count - 1; $i -ge 0; $i--) {
        $entryDate = Get-Date ($journals[$i].BaseName)
        $diff = ($lastDate - $entryDate).Days
        if ($diff -eq 0 -or $diff -eq 1) {
            $streak++
            $lastDate = $entryDate
        } else {
            break
        }
    }
}

Write-Output "==========================================="
Write-Output "  Learning Playground — Stats Dashboard"
Write-Output "==========================================="
Write-Output ""
Write-Output "  Days Active:     $activeDays"
Write-Output "  Current Streak:  $streak days"
Write-Output "  Total Hours:     $totalHours"
Write-Output "  Chapters Done:   $completedChapters / $totalChapters ($pctComplete%)"
Write-Output "  DSA Solved:      $dsaSolved problems"
Write-Output "  Journal Entries: $totalDays"
Write-Output ""
Write-Output "  Latest entries:"
$journals[-3..-1] | ForEach-Object { 
    $name = $_.BaseName
    $hourMatch = Select-String -Path $_.FullName -Pattern "Total Hours.*" | Select-Object -First 1
    $hours = if ($hourMatch) { $hourMatch.Line } else { "" }
    Write-Output "    $name  $hours"
}
Write-Output ""

if ($streak -gt 0) {
    $message = switch ($streak) {
        { $_ -ge 30 } { "INCREDIBLE! 30+ day streak!" }
        { $_ -ge 21 } { "Amazing! 3 weeks strong!" }
        { $_ -ge 14 } { "Great! 2 week streak!" }
        { $_ -ge 7 }  { "Nice! 1 week streak!" }
        default        { "Keep going! Day $streak" }
    }
    Write-Output "  🔥 $message"
}

Write-Output ""
Write-Output "==========================================="
