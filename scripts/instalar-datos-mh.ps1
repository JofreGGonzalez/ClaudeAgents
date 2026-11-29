# Instala los datos de apoyo de los agentes mh-content-creator y scribus-expert
# (Windows / PowerShell). Ejecutar DESPUES de scripts\install.ps1.
# No sobrescribe ficheros mas nuevos que los del repo (robocopy /XO).
$ErrorActionPreference = "Stop"
$Repo = (Resolve-Path "$PSScriptRoot\..").Path
$Datos = Join-Path $Repo "datos"
$ClaudeHome = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { "$HOME\.claude" }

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
Write-Host ""
Write-Host "Faltan por copiar a mano (no estan en GitHub por tamano/derechos):"
Write-Host "  - Desktop\Monster Hunter\  (Frames, Iconos, Monstruos... ~1 GB de imagenes)"
Write-Host "  - Documents\MH_Fichas\fandom\en\  (copia local de la wiki EN, ~180 MB)"
Write-Host "Ademas: Scribus y Python instalados, y la extension Claude in Chrome."
Write-Host "Reinicia Claude Code."