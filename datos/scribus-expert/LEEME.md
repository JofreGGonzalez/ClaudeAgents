# Conocimiento persistente: Scribus / proyectos del usuario

Leer al empezar cualquier tarea de Scribus en este equipo.

## Proyecto «MonsterHunterScribus» (bestiario A4, una ficha por monstruo)
- `MonsterHunter_plantilla.md` — ficha de plantilla completa: configuración, fuentes, colores, anatomía de la página (coordenadas en mm), variantes, diferencias Gen1/2/3, cómo editar sin romper y procedimiento para documentos nuevos. **Empezar por aquí.**
- `MonsterHunter_recursos.md` — carpeta `C:\Users\jofre\Desktop\Monster Hunter`: estructura, convención de nombres, resolución, huecos.
- `MonsterHunter_imagenes.json` / `.csv` — índice monstruo → título, icono preferido y alternativas, partes rompibles, datos de `monsters.json` y uso actual.
- `analisis\Gen{1,2,3}_analisis.json` — volcado de todos los marcos con rol (salida de `analizar_sla.py --json`).
- `analisis\Gen{1,2,3}_datos.json` — contenido de cada ficha en formato de datos del generador.
- `analisis\referencia_*.png` — capturas del PDF de Gen1.

## Scripts (`scripts\`)
- `analizar_sla.py` — analizador de .sla (Python normal; `--resumen`, `--roles`, `--fichas`, `--json`).
- `indexar_imagenes.py` — regenera el índice de imágenes.
- `generar_paginas_mh.py` — `extraer` (página → JSON) y `generar` (JSON → .sla nuevo o anexado, clonando la página modelo).
- `ajustar_maquetacion_mh.py` — DENTRO de Scribus, tras `generar`: recoloca bloques segun el texto real, cuerpos, iconos de habitat y ficha lateral (ver plantilla §6).
- `combinar_fichas_gen3.py` / `combinar_fichas_gen4.py` — concatenan las fichas de mh-content-creator (`Documents\MH_Fichas\GenN\`) en el orden de `ORDEN_GenN.json` y escriben `datos_GenN.json` junto al script (entrada de `generar`). Para una Gen nueva, copiar el de Gen4.
- `combinar_fichas.py` — combinador genérico para Gen5 en adelante: `--gen N [--parte 1|2] [--nuevas]`. Regla del usuario: con más de 50 monstruos, dos documentos (`ClaudeGenN_Parte1.sla` y `ClaudeGenN_Parte2.sla`) según el campo `parte` de ORDEN_GenN.json; si no existe ese campo, se divide por la mitad.
- `anexar_paginas_sla.py` — anexa las paginas de un .sla (generado y ajustado aparte) al final de otro, sin tocar las existentes. Renumera las paginas y reasigna los ItemID. Usarlo para ampliar un documento ya ajustado. `combinar_fichas_gen4.py --nuevas` prepara solo las fichas con `"nueva": true`. `ajustar_maquetacion_mh.py --desde N` ajusta solo desde la pagina N.
- `regenerar_parte.ps1 -Gen N [-Parte K]` — proceso completo en un comando (copia fechada del .sla si existe -> combinar -> generar -> ajustar -> verificar; logs en `analisis\`). Usado para ClaudeGen5 (26/11/2026). Intros en verso (`\n`) se centran solas en `combinar_fichas.py`.
- `verificar_sla_scribus.py` — se ejecuta DENTRO de Scribus: desbordamientos, ajuste de cuerpo, imágenes, solapes, guardado y PDF.
- `ejemplo_datos.json` — datos de ejemplo (Rathalos, Apceros, Fatalis extraídos + Zinogre con marcadores).

## Scribus en este equipo
`C:\Program Files\Scribus 1.6.5\Scribus.exe -g -ns -py script.py arg1 arg2` funciona sin GUI y se cierra solo.
**Argumentos SIN `--`** (con `--` el script no se ejecuta). Python del sistema 3.10 sin Pillow/PyMuPDF: para renderizar PDF crear un venv temporal (`pip install pymupdf pillow`).
Originales del usuario en el Escritorio: **solo lectura**; trabajar siempre sobre copias.
