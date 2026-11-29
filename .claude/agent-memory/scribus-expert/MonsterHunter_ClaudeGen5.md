---
name: monsterhunter-claudegen5
description: Estado de ClaudeGen5_Parte1.sla (52 p.) y ClaudeGen5_Parte2.sla (47 p.) en el Escritorio (26/11/2026), como regenerarlos y decisiones por defecto pendientes de revision del usuario.
metadata:
  type: project
---

# ClaudeGen5 en dos partes (generado el 26/11/2026)

- `C:\Users\jofre\Desktop\ClaudeGen5_Parte1.sla`: **52 p.** (23 pequeños + 29 grandes, ORDEN_Gen5 1–52).
- `C:\Users\jofre\Desktop\ClaudeGen5_Parte2.sla`: **47 p.** (15 dragones ancianos + 32 variantes, incluidos los 6 Apex; ORDEN 53–99).
- Primera generacion con la regla de division ([[monsterhunter-reglas]]). Entradas: `Documents\MH_Fichas\Gen5\` (campo `parte`: "parte1"/"parte2").
- Verificado en Scribus: 0 desbordamientos, 0 imagenes rotas, originales intactos (md5). Renders revisados: Canyne, Capabra/Gowngoat, Garangolm, Magnamalo, Tobi-Kadachi, Gaismagorm, Ibushi, Narwa de Trueno, Diablos Apex, Espinas Llameante, Vaal Hazak Espóreo.
- **Regenerar con un comando** (hace copia fechada antes): `powershell -ExecutionPolicy Bypass -File C:\Users\jofre\.claude\scribus-expert\scripts\regenerar_parte.ps1 -Gen 5 -Parte 2` (~4 min). Previsto para cuando mh-content-creator contraste con la wiki ES las fichas 66–99 (Gaismagorm, Malzeno y 32 variantes, todas en la Parte2).
- **26/11/2026 21:41: Parte2 regenerada** con las fichas 66–99 contrastadas con la wiki ES (copia previa: `Desktop\ClaudeGen5_Parte2_backup_2026-11-26_2141.sla`). Resultado: 0 imágenes rotas, pero **Gaismagorm (p.2) desborda**: los textos nuevos (intro 321, Fisiología 615, Talento 474 car.) no caben ni a 10 pt. La versión anterior cabía con 286/528/474 → hay que recortar unos 125 car. o más (intro ≤290, Fisiología ≤520) en el JSON y volver a ejecutar regenerar_parte.ps1. No se recortó por iniciativa propia (el contenido es de mh-content-creator). **Resuelto el 27/11/2026:** mh-content-creator recortó Gaismagorm (285/521/474), se regeneró (copia `ClaudeGen5_Parte2_backup_2026-11-27_1630.sla`) y la Parte2 queda con 0 desbordamientos y 0 imágenes rotas; Gaismagorm con intro a 11 pt, cuerpo a 10 y comportamiento a 11. Varias páginas bajaron de cuerpo (Malzeno, Rathalos Apex y Bishaten Sanguina a 10/10,5; ver el log de ajuste).
- Ajustes nuevos: `combinar_fichas.py` centra automaticamente las intros en verso (con `\n`): Ibushi de Viento y Narwa de Trueno. Debilidades sin dato -> «[Pendiente]» (antes «[PEND.]»): Canyne, Grimalkyne. Gaismagorm (P2 p.2) solo cabe con la intro a 10,5 pt y cuerpo 10 (nuevo ultimo recurso del ajuste). Narwa de Trueno: comportamiento a 10,5 acaba en y=268,7 (justo, como Shagaru en Gen4). Ficha lateral 87 mm en Garangolm y Tobi-Kadachi.
- Cuerpos a 10 pt: Goss Harag, Magnamalo, Somnacanth (P1); Gaismagorm, Malzeno (P2).

**How to apply:** decisiones POR DEFECTO pendientes de revision (detalle en `ORDEN_Gen5.md` §B–E):
- Bandas Ciudad (12): Xeno'jiiva, Safi'jiiva, Zorah Magdaros, Shara Ishvalda, Narwa de Trueno, Narwa la Creadora, Ibushi, Gaismagorm, Kushala/Teostra/Shagaru Magala/Valstrax Carmesí Elevados. ¿Mundo? Safi'jiiva, Shara Ishvalda, Narwa la Creadora. Candidatos a banda con 5 estrellas: Nergigante, Bégimo, Malzeno, Malzeno Primordial. Todas las estrellas «a confirmar».
- Titulos con otro nombre (§C): Gowngoat, Cortos, Behemoth, «Narwa la Serpiente del Trueno», «Ibushi la Serpiente Viento», Leshen Ancestral, Bishaten Naranja Sanguíneo, Flaming Espinas (el PNG dice «Espinas Llameante»), Valstrax Resplandor Carmesí... Ninguno usa Agnaktor. Canyne con icono Interrogante.
- Envergadura «[Pendiente]» en los 23 pequeños y 10 grandes/variantes (§E). Clases nuevas «Dracoalado», «Relicto». Colaboraciones (Leshen, Bégimo) y generacion dudosa (Gajau, Espinas).
