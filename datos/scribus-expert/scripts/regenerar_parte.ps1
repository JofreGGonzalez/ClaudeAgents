# Regenera de un tiron una parte (o una generacion entera) de los documentos ClaudeGenN.
#   powershell -ExecutionPolicy Bypass -File regenerar_parte.ps1 -Gen 5 -Parte 2
#   powershell -ExecutionPolicy Bypass -File regenerar_parte.ps1 -Gen 6            (sin -Parte: un solo ClaudeGen6.sla, <=50 monstruos)
# Pasos: copia de seguridad fechada del .sla si existe -> combinar_fichas.py -> generar_paginas_mh.py generar
#        (plantilla Gen1, modelo 0) -> ajustar_maquetacion_mh.py (en Scribus) -> verificar_sla_scribus.py (en Scribus).
# Logs: ...\scribus-expert\analisis\ClaudeGenN[_ParteK].ajuste.log / .verificacion.log
# Tarda ~4-5 min por cada 50 paginas. Creado el 26/11/2026 para regenerar ClaudeGen5_Parte2 cuando se
# contrasten con la wiki ES las fichas 66-99 (Gaismagorm, Malzeno y las 32 variantes).
param([Parameter(Mandatory = $true)][int]$Gen, [int]$Parte = 0)
$ErrorActionPreference = 'Stop'
$S = 'C:\Users\jofre\.claude\scribus-expert\scripts'
$A = 'C:\Users\jofre\.claude\scribus-expert\analisis'
$SCRIBUS = 'C:\Program Files\Scribus 1.6.5\Scribus.exe'
$suf = if ($Parte) { "_Parte$Parte" } else { '' }
$sla = "C:\Users\jofre\Desktop\ClaudeGen$Gen$suf.sla"
$datos = Join-Path $S "datos_Gen$Gen$suf.json"

if (Test-Path $sla) {
    $bk = $sla -replace '\.sla$', ("_backup_{0:yyyy-MM-dd_HHmm}.sla" -f (Get-Date))
    Copy-Item $sla $bk
    Write-Host "copia de seguridad: $bk"
}
Push-Location $S
try {
    if ($Parte) { python combinar_fichas.py --gen $Gen --parte $Parte } else { python combinar_fichas.py --gen $Gen }
    if ($LASTEXITCODE) { throw 'combinar_fichas.py fallo' }
    python generar_paginas_mh.py generar --plantilla 'C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla' --modelo 0 --datos $datos --salida $sla --sobrescribir
    if ($LASTEXITCODE) { throw 'generar_paginas_mh.py fallo' }
    & $SCRIBUS -g -ns -py (Join-Path $S 'ajustar_maquetacion_mh.py') $sla --guardar $sla | Out-Null
    Move-Item "$sla.ajuste.log" (Join-Path $A "ClaudeGen$Gen$suf.ajuste.log") -Force
    & $SCRIBUS -g -ns -py (Join-Path $S 'verificar_sla_scribus.py') $sla --log (Join-Path $A "ClaudeGen$Gen$suf.verificacion.log") | Out-Null
    Write-Host '--- ajuste ---'; Get-Content (Join-Path $A "ClaudeGen$Gen$suf.ajuste.log") -Encoding UTF8 | Select-String 'NO CABE|DESBORDA|AVISO|no cabe|problemas'
    Write-Host '--- verificacion ---'; Get-Content (Join-Path $A "ClaudeGen$Gen$suf.verificacion.log") -Encoding UTF8 | Select-Object -Last 3
} finally { Pop-Location }
