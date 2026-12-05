# Guarda a chave da ElevenLabs num arquivo só seu, sem mostrar a chave na tela (Windows).
# Uso: powershell -ExecutionPolicy Bypass -File kit\guardar-chave-elevenlabs.ps1
$Pasta = Join-Path $env:USERPROFILE ".config\videos"
$Arq = Join-Path $Pasta "elevenlabs.env"
New-Item -ItemType Directory -Force -Path $Pasta | Out-Null

Write-Host "Cole a chave da ElevenLabs e aperte Enter."
Write-Host "As letras não aparecem na tela. É normal."
$Seguro = Read-Host "Chave" -AsSecureString
$Ptr = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($Seguro)
$Chave = [System.Runtime.InteropServices.Marshal]::PtrToStringBSTR($Ptr)
[System.Runtime.InteropServices.Marshal]::ZeroFreeBSTR($Ptr)
$Chave = ($Chave -replace '[\s"'']', '')
if ([string]::IsNullOrEmpty($Chave)) { Write-Host "Nada foi colado. Rode de novo."; exit 1 }

# Grava sem BOM, para o arquivo ser lido por qualquer programa.
[System.IO.File]::WriteAllText($Arq, "ELEVENLABS_API_KEY=$Chave`n", (New-Object System.Text.UTF8Encoding($false)))
$Chave = $null
Write-Host "Pronto. A chave ficou guardada em $Arq"
