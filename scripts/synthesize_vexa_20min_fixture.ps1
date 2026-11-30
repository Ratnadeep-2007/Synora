$ErrorActionPreference = 'Stop'
$fixtureDir = Join-Path $PSScriptRoot '../artifacts/vexa_20min_test'
$fixture = Get-Content (Join-Path $fixtureDir 'ground_truth.json') -Raw | ConvertFrom-Json
$category = New-Object -ComObject SAPI.SpObjectTokenCategory
$category.SetId('HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech_OneCore\Voices', $false)
$tokens = $category.EnumerateTokens()
$voices = @{}
foreach ($voiceName in @('David','Mark','Zira')) {
    for ($i=0; $i -lt $tokens.Count; $i++) {
        if ($tokens.Item($i).GetDescription().Contains($voiceName)) {
            $voice = New-Object -ComObject SAPI.SpVoice
            $voice.Voice = $tokens.Item($i)
            $voices[$voiceName] = $voice
        }
    }
    if (!$voices.ContainsKey($voiceName)) { throw "Missing voice: $voiceName" }
}
foreach ($entry in $fixture.entries) {
    $voice = $voices[$entry.voice]
    $voice.Rate = 0
    $wavePath = Join-Path $fixtureDir ('turn_' + ('{0:D2}' -f [int]$entry.index) + '.wav')
    $stream = New-Object -ComObject SAPI.SpFileStream
    $stream.Format.Type = 38 # 48 kHz, 16-bit, mono
    $stream.Open($wavePath,3,$false)
    $voice.AudioOutputStream = $stream
    [void]$voice.Speak($entry.text)
    $stream.Close()
    if (([int]$entry.index % 10) -eq 0) { Write-Output ('Synthesized turn ' + $entry.index + ' / 60') }
}
Write-Output 'Synthesized all 60 turns using David, Mark, and Zira.'
