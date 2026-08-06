$passageDir = "c:\Users\林正澔\Desktop\myweb\passage"
$introDir = "c:\Users\林正澔\Desktop\myweb\intro"

# Fix article files: ../intro/ -> (nothing, same directory)
Get-ChildItem -Path $passageDir -Filter "article_*.html" | ForEach-Object {
  $content = Get-Content $_.FullName -Raw
  $content = $content -replace '../intro/', ''
  Set-Content $_.FullName -Value $content -NoNewline
}

# Fix article_template.html
$tplPath = Join-Path $passageDir "article_template.html"
if (Test-Path $tplPath) {
  $content = Get-Content $tplPath -Raw
  $content = $content -replace '../intro/', ''
  Set-Content $tplPath -Value $content -NoNewline
}

# Fix intro/index.html: ../passage/ -> (nothing, same directory)
$idxPath = Join-Path $introDir "index.html"
$content = Get-Content $idxPath -Raw
$content = $content -replace '../passage/', ''
Set-Content $idxPath -Value $content -NoNewline

# Fix intro/passage.html: ../intro/ or similar
$passagePage = Join-Path $introDir "passage.html"
if (Test-Path $passagePage) {
  $content = Get-Content $passagePage -Raw
  $content = $content -replace '../intro/', ''
  Set-Content $passagePage -Value $content -NoNewline
}

Write-Host "All path references fixed for flat deployment."