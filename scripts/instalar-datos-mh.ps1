# Instala los datos de apoyo de los agentes mh-content-creator y scribus-expert
# (Windows / PowerShell). Ejecutar DESPUES de scripts\install.ps1.
# No sobrescribe ficheros mas nuevos que los del repo (robocopy /XO).
$ErrorActionPreference = "Stop"
$Repo = (Resolve-Path "$PSScriptRoot\..").Path
$Datos = Join-Path $Repo "datos"
$ClaudeHome = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { "$HOME\.claude" }

# Sustituye %USERPROFILE% por la carpeta personal real en los ficheros de texto copiados
# (los .sla usan rutas relativas y no hacen falta).
function ExpandirRutas($carpeta) {
  $real = $HOME
  $esc  = $HOME -replace '\\', '\\'
  $ext  = '.md', '.py', '.ps1', '.json', '.csv', '.txt'
  Get-ChildItem $carpeta -Recurse -File | Where-Object { $ext -contains $_.Extension.ToLower() } | ForEach-Object {
    $b = [IO.File]::ReadAllBytes($_.FullName)
    $bom = ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB -and $b[2] -eq 0xBF)
    $enc = New-Object System.Text.UTF8Encoding($bom)
    $txt = $enc.GetString($b); if ($bom) { $txt = $txt.Substring(1) }
    if ($txt.Contains('%USERPROFILE')) {
      $txt = $txt.Replace('%USERPROFILE_ESC%', $esc).Replace('%USERPROFILE%', $real)
      [IO.File]::WriteAllText($_.FullName, $txt, $enc)
    }
  }
}
function Copiar($origen, $destino) {
  New-Item -ItemType Directory -Force -Path $destino | Out-Null
  robocopy $origen $destino /E /XO /NFL /NDL /NJH /NJS | Out-Null
  Write-Host "  OK $destino"
}

# 1) Scripts, plantillas y analisis de scribus-expert
Copiar "$Datos\scribus-expert" "$ClaudeHome\scribus-expert"
# 2) Fichas documentadas (Gen3-Gen6) y formato de intercambio
Copiar "$Datos\MH_Fichas" "$HOME\Documents\MH_Fichas"
# 3) Documentos Scribus de referencia (Gen1-Gen6) en el Escritorio
Copiar "$Datos\sla" "$HOME\Desktop"
# 4) Memoria personal de Claude (reglas Monster Hunter) en la carpeta de proyecto del HOME
$Proy = ($HOME -replace '[:\\/]', '-')
$MemDir = Join-Path $ClaudeHome "projects\$Proy\memory"
Copiar "$Datos\memoria-usuario" $MemDir
# 4b) Poner la ruta real de este usuario en los scripts y documentos copiados
ExpandirRutas "$ClaudeHome\scribus-expert"
ExpandirRutas "$HOME\Documents\MH_Fichas"
ExpandirRutas $MemDir
Write-Host "  OK rutas adaptadas a $HOME"

# 5) Recursos pesados (imagenes ~1 GB y copia de la wiki EN) desde la Release privada.
#    Requiere GitHub CLI con sesion iniciada (gh auth login).
$gh = (Get-Command gh -ErrorAction SilentlyContinue).Source
if (-not $gh -and (Test-Path "C:\Program Files\GitHub CLI\gh.exe")) { $gh = "C:\Program Files\GitHub CLI\gh.exe" }
if (-not $gh) {
  Write-Host "  ! gh no esta instalado: winget install GitHub.cli ; luego gh auth login y vuelve a ejecutar."
} else {
  $tmp = Join-Path $env:TEMP "mh-recursos"
  New-Item -ItemType Directory -Force -Path $tmp | Out-Null
  & $gh release download v1 --repo JofreGGonzalez/MH-Recursos --dir $tmp --clobber
  if ($LASTEXITCODE -eq 0) {
    Expand-Archive "$tmp\Monster_Hunter_Desktop.zip" "$HOME\Desktop\Monster Hunter" -Force
    Expand-Archive "$tmp\MH_Fichas_fandom.zip" "$HOME\Documents\MH_Fichas\fandom" -Force
    Write-Host "  OK imagenes y wiki instaladas"
    Remove-Item $tmp -Recurse -Force
  } else { Write-Host "  ! No se pudo descargar la Release (revisa gh auth login)." }
}
Write-Host ""
Write-Host "Ademas: Scribus y Python instalados, y la extension Claude in Chrome."
Write-Host "Reinicia Claude Code."