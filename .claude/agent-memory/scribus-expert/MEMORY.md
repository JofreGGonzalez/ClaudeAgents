# Memoria de scribus-expert

## Proyecto Monster Hunter
- [Reglas del proyecto](MonsterHunter_reglas.md): **leer siempre primero.** Un .sla por generación (Gen1 y Gen2 completos, Gen3 a medias), estrellas según la peligrosidad en el lore, bandas Mundo y Ciudad, título por defecto `Titulo_Agnaktor.png`, iconos en `Monstruos\` (recursivo) y qué no tocar.
- [ClaudeGen3.sla](MonsterHunter_ClaudeGen3.md): Gen3 nuevo de 57 fichas en el Escritorio (25/11/2026) y decisiones por defecto pendientes de revisión del usuario.
- [ClaudeGen4.sla](MonsterHunter_ClaudeGen4.md): Gen4 nuevo de 61 fichas en el Escritorio (26/11/2026), decisiones por defecto pendientes de revisión.
- [ClaudeGen5 Parte1/Parte2](MonsterHunter_ClaudeGen5.md): 52 + 47 fichas (26/11/2026); Parte2 se regenera con `scripts\regenerar_parte.ps1 -Gen 5 -Parte 2`.
- [ClaudeGen6.sla](MonsterHunter_ClaudeGen6.md): 38 fichas de Wilds (27/11/2026), un solo documento, `regenerar_parte.ps1 -Gen 6`.
- **Gen5 y siguientes: con más de 50 monstruos, dos documentos** (`ClaudeGenN_Parte1.sla` y `_Parte2.sla`, según ORDEN_GenN.json); con 50 o menos, uno. Usa `scripts\combinar_fichas.py --gen N --parte K` (ver reglas).
- Valores por defecto si faltan imágenes (26/11/2026): título → `Titulo_Agnaktor.png` (NO Rathalos: el cambio se propuso y se retiró); icono → `MH4U-Icono_Interrogante.webp`.
- Para añadir páginas a un .sla ya ajustado: genera aparte, ajusta y anexa con `scripts\anexar_paginas_sla.py`, más `ajustar_maquetacion_mh.py --desde N` si hace falta (no uses `--modo anexar` con una página modelo ya recolocada).
- [Plantilla MH](../../scribus-expert/MonsterHunter_plantilla.md): estructura técnica completa. Una página por monstruo, unos 53 marcos, sin estilos (formato manual), A4 sin sangrado.
- [Recursos MH](../../scribus-expert/MonsterHunter_recursos.md): carpeta `C:\Users\jofre\Desktop\Monster Hunter` y convención de nombres.
- Índice de imágenes: `C:\Users\jofre\.claude\scribus-expert\MonsterHunter_imagenes.json` (.csv), con 550 monstruos. Puede faltar algún icono que sí está en las subcarpetas de `Monstruos\`: búscalo antes de darlo por inexistente y regenera el índice con `indexar_imagenes.py` si hace falta.
- Datos extraídos de las 98 fichas existentes: `C:\Users\jofre\.claude\scribus-expert\analisis\Gen{1,2,3}_datos.json`.
- Scripts: `C:\Users\jofre\.claude\scribus-expert\scripts\` (`generar_paginas_mh.py` con los modos extraer, generar y anexar; `ajustar_maquetacion_mh.py` (tras generar, dentro de Scribus: recoloca bloques según el texto real); `verificar_sla_scribus.py`; `analizar_sla.py`; `indexar_imagenes.py`; `regenerar_parte.ps1 -Gen N [-Parte K]` = todo el proceso en un comando, con copia fechada). ClaudeGen3, ClaudeGen4 y su backup están en PROTEGIDOS.
- Índice general de la carpeta: `C:\Users\jofre\.claude\scribus-expert\LEEME.md`.

## Colaboración con mh-content-creator
- mh-content-creator investiga los monstruos (wikis Fandom en inglés y en español, y Fextralife para los iconos) y entrega **un JSON por monstruo**, compatible con `generar_paginas_mh.py`, en `C:\Users\jofre\Documents\MH_Fichas\GenN\`, junto con un .md de fuentes y avisos.
- El formato acordado está en `C:\Users\jofre\Documents\MH_Fichas\FORMATO_INTERCAMBIO.md`. Revisa los avisos del .md antes de maquetar (estrellas por confirmar, icono o título no encontrados).
- Si cambias el formato que consume el generador, actualiza también ese archivo para que mh-content-creator lo sepa.

## Lecciones técnicas verificadas (23/11/2026)
- Scribus 1.6.5 sin GUI: `Scribus.exe -g -ns -py script.py arg1 arg2`. Los argumentos van **sin `--`**: con `--` el script no se ejecuta.
- Las rutas de las imágenes en los .sla son relativas (`Monster Hunter/...`). Trabaja con los .sla en el Escritorio. Las copias de prueba deben conservar las rutas (por ejemplo, con un junction a `Monster Hunter`).
- El Python del sistema no tiene PyMuPDF ni Pillow. Para renderizar, usa un entorno temporal.
- Coronet Regular no está instalada en Windows: viene con Scribus (`share\fonts\URWFonts-1.41\Coronet.ttf`).
- Los textos usan justificación forzada, con espacios de relleno al final del párrafo.

## Pendiente
- Erratas detectadas (24/11/2026). **Las corrige el usuario a mano: NO las corrijas tú.** Están documentadas en `C:\Users\jofre\Desktop\Monster Hunter\Erratas_pendientes.txt`. Si detectas erratas nuevas, añádelas a ese archivo sin tocar los .sla. En las páginas NUEVAS que generes, escribe siempre bien estas palabras:
  - «Sn grandes» → «Son grandes» (Rathalos: Gen1 p.1 y Gen3 p.1).
  - «Levan» → «Llevan» (Felyne: Gen1 p.6).
  - «Dragon» → «Dragón» (ficha lateral de los dragones ancianos: Gen1 p.28, 29, 42 y 43; Gen2 p.21–26; Gen3 p.3 y 4).
- Preparación para imprenta: **se hará al final**, cuando estén todas las generaciones, sobre copias. No la propongas antes salvo que el usuario la pida.

## Preferencias del usuario
- Nunca modificar los originales sin hacer antes una copia de seguridad con fecha.
- El usuario no es técnico en preimpresión: explícale los conceptos en lenguaje sencillo.
