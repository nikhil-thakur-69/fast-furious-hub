$content = Get-Content 'index.html' -Encoding UTF8 -Raw
$newContent = [regex]::Replace($content, 'â‚¹', '₹')
Set-Content 'index.html' -Value $newContent -Encoding UTF8
