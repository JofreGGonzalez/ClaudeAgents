---
name: monsterhunter-claudegen4
description: Estado de C:\Users\jofre\Desktop\ClaudeGen4.sla (Gen4 nuevo, 61 fichas, 26/11/2026) y decisiones por defecto que el usuario aun debe revisar.
metadata:
  type: project
---

# ClaudeGen4.sla (generado el 26/11/2026)

- `C:\Users\jofre\Desktop\ClaudeGen4.sla`: **61 paginas** (57 iniciales + 4 anexadas, ver abajo), orden de `C:\Users\jofre\Documents\MH_Fichas\Gen4\ORDEN_Gen4.json` (5 pequeños, 16 grandes, 6 dragones ancianos, 30 variantes; Kirin Boreal y Zar Dalamadur al final). Mismo procedimiento que [[monsterhunter-claudegen3]]: `scripts\combinar_fichas_gen4.py` -> `generar_paginas_mh.py generar` (plantilla Gen1, modelo 0) -> `ajustar_maquetacion_mh.py` -> `verificar_sla_scribus.py`. Resultado: 0 desbordamientos, 0 imagenes rotas (1890 enlaces relativos), originales intactos (md5).
- Las fichas Gen4 ya traen estrellas, banda y titulo PNG resueltos: el combinador solo parte «Wyvern de colmillos» y normaliza Dragón/«Dragón anciano». Sin intros en verso en Gen4.
- Cuerpos: casi todo a 11 pt; 10,5 en Ahtal-Ka, Valstrax, Rathalos Maldito, Tengen Mizutsune; **10 pt Nakarkos** (p.25, textos de 478/507 car.). Ficha lateral 81 mm en Glavenus, Zamtrios, Valstrax, Kecha Wacha Índigo, Tengen Mizutsune. Shagaru Magala: comportamiento a 10,5 llega a y=268,9 (justo).
- **26/11/2026, ampliado a 61 paginas** (copia previa: `Desktop\ClaudeGen4_backup_2026-11-26.sla`, que contiene las 57). Paginas 58-61, marcadas `"nueva": true` en ORDEN_Gen4.json:
  - 58: Yian Garuga Cíclope, 4,5 estrellas, con Titulo_Yian garuga Ojo Muerto.png. Es una ficha distinta del Cicatrizado de Gen1, por decision del usuario.
  - 59: Nef-Garmat, banda Ciudad.
  - 60: Zerureusu, 5 estrellas.
  - 61: Duremudira, 5 estrellas.
  - Las p.59-61 llevan Titulo_Agnaktor.png e icono Interrogante (no existen ni su titulo ni su icono). Envergadura «[Pendiente]» en Nef-Garmat y Duremudira.
  - Procedimiento: `combinar_fichas_gen4.py --nuevas` -> `generar` (modo nuevo, en el scratchpad con un junction a Monster Hunter) -> ajuste -> `anexar_paginas_sla.py`. Las 57 paginas quedaron byte a byte identicas.
  - Cuerpos: Nef-Garmat a 10,5 pt; Duremudira a 10 pt, aunque le sobran unos 5 mm.
- El ajuste tardo ~6 min y la exportacion de PDF completo pesa ~83 MB.

**How to apply:** cambios en Gen4 -> editar ClaudeGen4.sla con copia de seguridad fechada, o regenerar con los scripts. Decisiones POR DEFECTO pendientes de revision del usuario:
- Bandas: Mundo = Dalamadur, Zar Dalamadur; Ciudad = Dah'ren Mohran, Gogmazios, Nakarkos, Shagaru Magala, Ahtal-Ka. Candidatos a banda con 5 estrellas: Valstrax, Gore Magala Caótico, Diablos Sanguinario. Todas las estrellas «a confirmar» (ORDEN_Gen4.md §C).
- Titulos sustituidos (tabla §B de ORDEN_Gen4.md), muchos en ingles o traduccion del ingles; «Azuros Yelmo Rojo» con errata en el PNG. Diablos Sanguinario y Fulmen Astalos con Titulo_Agnaktor.png.
- Envergadura «[Pendiente]»: Maccao, Gammoth Glacial, Malfestio Nébula, Ceanataur Férreo.
- Clases nuevas tal cual: «Anfibio», «Temnoceran», «???» (Gore Magala y Caótico). Virus del Frenesí vs «Cólera». Elementos dudosos (ORDEN_Gen4.md §A.4).

Relacionado: [[monsterhunter-reglas]]
