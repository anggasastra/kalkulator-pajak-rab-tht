$names = @('THT_KEYSTORE_PASSWORD', 'THT_KEY_PASSWORD')
$result = @()
foreach ($n in $names) {
    foreach ($t in @('User', 'Machine', 'Process')) {
        $v = [Environment]::GetEnvironmentVariable($n, $t)
        if ($null -eq $v) { $s = 'ABSENT' }
        elseif ($v.Length -eq 0) { $s = 'EMPTY' }
        else { $s = 'SET len=' + $v.Length }
        $result += ($n + ' ' + $t + ': ' + $s)
    }
}
$result
