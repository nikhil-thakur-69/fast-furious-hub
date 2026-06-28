$ErrorActionPreference = "Stop"

$htmlPath = "index.html"
$imagesDir = "images"

# 1. Read HTML with UTF8
$content = [System.IO.File]::ReadAllText($htmlPath, [System.Text.Encoding]::UTF8)

# 2. Fix Encoding
$content = $content.Replace('â‚¹', '₹')
$content = $content.Replace('â,¹', '₹')
$content = $content.Replace('Est. ₹', '₹')
$content = $content.Replace('Est. â‚¹', '₹')
$content = $content.Replace('Est. â,¹', '₹')

# 3. Update Pricing
$content = [regex]::Replace($content, '(?i)(Bugatti Bolide.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹38.8 Crore')
$content = [regex]::Replace($content, '(?i)(Bugatti Chiron.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹19.21 Crore')
$content = [regex]::Replace($content, '(?i)(Koenigsegg Agera.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹25.00 Crore')
$content = [regex]::Replace($content, '(?i)(Koenigsegg Jesko.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹25.00 Crore')
$content = [regex]::Replace($content, '(?i)(Pagani Zonda R.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹20.00 Crore')
$content = [regex]::Replace($content, '(?i)(Pagani Huayra.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹20.00 Crore')
$content = [regex]::Replace($content, '(?i)(Rolls-Royce Phantom.*?<p[^>]*class="car-price"[^>]*>)[^<]+', '${1}₹8.99 Crore')

# 4. Fix Image Links
$actualFiles = Get-ChildItem -Path $imagesDir | Select-Object -ExpandProperty Name
$pattern = '<img[^>]+src="images/([^"]+)"'
$matches = [regex]::Matches($content, $pattern)

foreach ($match in $matches) {
    $src = $match.Groups[1].Value
    if ($actualFiles -notcontains $src) {
        $nameNoExt = [System.IO.Path]::GetFileNameWithoutExtension($src).ToLower().Replace('_', ' ').Replace('-', ' ')
        $bestMatch = $null
        
        foreach ($actual in $actualFiles) {
            $actualNoExt = [System.IO.Path]::GetFileNameWithoutExtension($actual).ToLower().Replace('_', ' ').Replace('-', ' ')
            if ($nameNoExt -match $actualNoExt -or $actualNoExt -match $nameNoExt) {
                $bestMatch = $actual
                break
            }
        }
        
        if ($bestMatch) {
            Write-Host "Replacing images/$src with images/$bestMatch"
            $content = $content.Replace("images/$src", "images/$bestMatch")
        } else {
            Write-Host "Could not find match for images/$src"
        }
    }
}

# 5. Write back with UTF8 BOM
[System.IO.File]::WriteAllText($htmlPath, $content, [System.Text.Encoding]::UTF8)

Write-Host "Done."
