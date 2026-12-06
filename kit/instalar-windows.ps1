# Instalador do kit de vídeos com IA para Windows (PowerShell).
# ATENÇÃO: este script não foi testado num Windows de verdade. Veja o INSTALAR-WINDOWS.md.
# Pode ser rodado de novo: só instala o que falta.
# Uso (na pasta do repositório skills-de-video-publico-oficial):
#   powershell -ExecutionPolicy Bypass -File kit\instalar-windows.ps1

$ErrorActionPreference = "Continue"
$Kit = Split-Path -Parent $MyInvocation.MyCommand.Path
$Casa = $env:USERPROFILE
$ClaudeDir = Join-Path $Casa ".claude"
$SkillsDir = Join-Path $ClaudeDir "skills"
$Fontes = Join-Path $Casa ".local\share\videos-kit"
$Oks = New-Object System.Collections.ArrayList
$Erros = New-Object System.Collections.ArrayList

function Titulo($t) { Write-Host ""; Write-Host "== $t ==" -ForegroundColor Cyan }
function Tem($cmd) { return [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }
function Atualizar-Path {
    $m = [System.Environment]::GetEnvironmentVariable("Path", "Machine")
    $u = [System.Environment]::GetEnvironmentVariable("Path", "User")
    $env:Path = "$m;$u"
}

Write-Host "Instalador do kit de vídeos com IA (Windows)."
Write-Host "Pode demorar alguns minutos. Se o Windows perguntar 'Deseja permitir...', clique em Sim."

# ---------------------------------------------------------------- winget
Titulo "1/7 winget (o instalador de programas do Windows)"
if (-not (Tem "winget")) {
    [void]$Erros.Add("winget|Atualize o 'Instalador de Aplicativo' na Microsoft Store e rode este script de novo.")
    Write-Host "Sem o winget não dá para continuar."
    $Erros | ForEach-Object { $p = $_.Split("|"); Write-Host ("X " + $p[0] + "  ->  " + $p[1]) -ForegroundColor Red }
    exit 1
}
[void]$Oks.Add("winget")

# ---------------------------------------------------------------- programas básicos
Titulo "2/7 Programas básicos (git, node, ffmpeg, uv, gh, python)"
function Instalar-Winget($cmd, $id) {
    if (Tem $cmd) { Write-Host "já tem: $cmd"; return }
    Write-Host "instalando: $id"
    winget install --id $id -e --silent --accept-package-agreements --accept-source-agreements
}
Instalar-Winget "git" "Git.Git"
Instalar-Winget "node" "OpenJS.NodeJS.LTS"
Instalar-Winget "ffmpeg" "Gyan.FFmpeg"
Instalar-Winget "uv" "astral-sh.uv"
Instalar-Winget "gh" "GitHub.cli"
Instalar-Winget "python" "Python.Python.3.12"
Atualizar-Path

# ---------------------------------------------------------------- Claude Code
Titulo "3/7 Claude Code"
if (Tem "claude") {
    Write-Host "já tem: claude"
} elseif (Tem "npm") {
    Write-Host "instalando o Claude Code pelo npm (pacote oficial da Anthropic)..."
    npm install -g "@anthropic-ai/claude-code"
    Atualizar-Path
    Write-Host "(Se mudar o jeito oficial de instalar, veja em https://docs.claude.com/en/docs/claude-code/setup)"
} else {
    Write-Host "aviso: o npm ainda não está disponível. Feche esta janela, abra de novo e rode o script outra vez."
}

# ---------------------------------------------------------------- Higgsfield
Titulo "4/7 Higgsfield (programa de linha de comando)"
if (Tem "higgsfield") {
    Write-Host "já tem: higgsfield"
} else {
    Write-Host "aviso: não sei se existe instalador da Higgsfield para Windows (não foi testado)."
    Write-Host "Veja https://github.com/higgsfield-ai/cli e siga as instruções de Windows, se houver."
}

# ---------------------------------------------------------------- skills de terceiros
Titulo "5/7 Skills de terceiros (HyperFrames e Higgsfield) e editonny"
if (Tem "npx") {
    npx --yes skills add heygen-com/hyperframes -g -y -a claude-code -s "*"
    npx --yes skills add higgsfield-ai/skills -g -y -a claude-code -s "*"
} else {
    Write-Host "aviso: o npx ainda não existe; pulei as skills de terceiros"
}
if ((Tem "git") -and (Tem "python")) {
    New-Item -ItemType Directory -Force -Path $Fontes | Out-Null
    $Ed = Join-Path $Fontes "editonny"
    if (Test-Path (Join-Path $Ed ".git")) {
        git -C $Ed pull --ff-only
    } else {
        git clone https://github.com/soumatheusgomes/editonny $Ed
    }
    if (Test-Path (Join-Path $Ed "install.py")) {
        Push-Location $Ed
        python install.py --target both
        Pop-Location
    }
}

# ---------------------------------------------------------------- skills do kit e regras
Titulo "6/7 Skills do kit, regras de vídeo e pastas"
New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null
$SkillsKit = Join-Path $Kit "skills"
if (Test-Path $SkillsKit) {
    Get-ChildItem -Directory $SkillsKit | ForEach-Object {
        $dest = Join-Path $SkillsDir $_.Name
        New-Item -ItemType Directory -Force -Path $dest | Out-Null
        Copy-Item -Path (Join-Path $_.FullName "*") -Destination $dest -Recurse -Force
        Write-Host "copiada: $($_.Name)"
    }
}
$RegrasKit = Join-Path $Kit "CLAUDE-video.md"
if (Test-Path $RegrasKit) {
    Copy-Item $RegrasKit (Join-Path $ClaudeDir "regras-video.md") -Force
    $ClaudeMd = Join-Path $ClaudeDir "CLAUDE.md"
    $Linha = "@~/.claude/regras-video.md"
    if (-not (Test-Path $ClaudeMd)) {
        Set-Content -Path $ClaudeMd -Value @("# Regras de vídeo (kit)", $Linha) -Encoding UTF8
        Write-Host "criado: $ClaudeMd"
    } elseif (-not (Select-String -Path $ClaudeMd -Pattern "regras-video.md" -SimpleMatch -Quiet)) {
        Add-Content -Path $ClaudeMd -Value @("", $Linha) -Encoding UTF8
        Write-Host "acrescentei uma linha no seu CLAUDE.md (o resto ficou como estava)"
    } else {
        Write-Host "o CLAUDE.md já importa as regras de vídeo"
    }
}
$Acervo = Join-Path $Casa "Downloads\Estúdio\Acervo"
foreach ($p in @("Pessoas", "Apresentadores IA", "Mascotes")) {
    New-Item -ItemType Directory -Force -Path (Join-Path $Acervo $p) | Out-Null
}
New-Item -ItemType Directory -Force -Path (Join-Path $Casa ".config\videos") | Out-Null
Write-Host "pastas prontas: Downloads\Estúdio\Acervo e .config\videos"

# ---------------------------------------------------------------- conferência
Titulo "7/7 Conferência"
function Confere-Cmd($nome, $cmd, $acao) {
    if (Tem $cmd) { [void]$Oks.Add($nome) } else { [void]$Erros.Add("$nome|$acao") }
}
Confere-Cmd "git" "git" "winget install --id Git.Git -e"
Confere-Cmd "node" "node" "winget install --id OpenJS.NodeJS.LTS -e"
Confere-Cmd "ffmpeg" "ffmpeg" "winget install --id Gyan.FFmpeg -e"
Confere-Cmd "uv" "uv" "winget install --id astral-sh.uv -e"
Confere-Cmd "gh (GitHub)" "gh" "winget install --id GitHub.cli -e"
Confere-Cmd "python" "python" "winget install --id Python.Python.3.12 -e"
Confere-Cmd "Claude Code (claude)" "claude" "npm install -g @anthropic-ai/claude-code (feche e abra o PowerShell antes)"
Confere-Cmd "Higgsfield (higgsfield)" "higgsfield" "veja o INSTALAR-WINDOWS.md (parte da Higgsfield)"
foreach ($s in @("editonny", "hyperframes", "higgsfield-generate", "reels-clone")) {
    if (Test-Path (Join-Path $SkillsDir "$s\SKILL.md")) { [void]$Oks.Add("skill $s") }
    else { [void]$Erros.Add("skill $s|veja o INSTALAR-WINDOWS.md (parte 'Se a editonny ou o HyperFrames não funcionarem')") }
}

Titulo "Resumo"
$Oks | ForEach-Object { Write-Host "OK  $_" -ForegroundColor Green }
$Erros | ForEach-Object { $p = $_.Split("|"); Write-Host ("FALTOU  " + $p[0] + "  ->  " + $p[1]) -ForegroundColor Red }

Write-Host ""
Write-Host "Falta fazer à mão (só na primeira vez):"
Write-Host "  1. Entrar no Claude:       digite  claude  e siga o login pelo navegador."
Write-Host "  2. Entrar na Higgsfield:   digite  higgsfield auth login  (se o programa estiver instalado)."
Write-Host "  3. Guardar a chave da ElevenLabs:  powershell -ExecutionPolicy Bypass -File kit\guardar-chave-elevenlabs.ps1"
Write-Host "  4. Entrar no GitHub:       digite  gh auth login"
if ($Erros.Count -eq 0) { Write-Host "`nTudo certo! Feche o PowerShell, abra de novo e siga o COMO-USAR.md." }
else { Write-Host "`nAlguma coisa faltou (linhas em vermelho). Faça o que está escrito e rode o script de novo." }
