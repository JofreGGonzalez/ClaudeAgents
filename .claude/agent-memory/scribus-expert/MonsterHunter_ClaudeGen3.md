---
name: monsterhunter-claudegen3
description: Estado de C:\Users\jofre\Desktop\ClaudeGen3.sla (Gen3 nuevo, 57 fichas, 25/11/2026) y decisiones por defecto que el usuario aun debe revisar.
metadata:
  type: project
---

# ClaudeGen3.sla (generado el 25/11/2026)

- `C:\Users\jofre\Desktop\ClaudeGen3.sla`: documento NUEVO de la 3.ª generacion, **57 paginas**, una por monstruo, en el orden de `C:\Users\jofre\Documents\MH_Fichas\Gen3\ORDEN_Gen3.json` (15 pequeños, 20 grandes, 5 dragones ancianos, 17 variantes). No incluye las p.1–5 copiadas de Gen1 del Gen3 antiguo. El `MonsterHunterScribus Gen3.sla` original NO se ha tocado.
- Hecho con `generar_paginas_mh.py generar` (plantilla Gen1, modelo p.1 Rathalos) + `ajustar_maquetacion_mh.py` dentro de Scribus (0 desbordamientos, 0 imagenes rotas). Para regenerar: `scripts\combinar_fichas_gen3.py` (concatena las fichas en orden, intro en verso de Lagiacrus del Abismo en 46/104,5/92 centrada 11 pt y clase «Wyvern de\ncolmillos» para los Zinogre; escribe datos_Gen3.json junto a si) -> generar `--sobrescribir` -> ajustar.
- Cuerpos: ~25 paginas a 11 pt (textos de 430-490 car.), como las paginas largas de Gen1/Gen2. Lagiacrus del Abismo (p.48) queda a 10 pt por la intro en verso de 6 lineas; Lagiacrus (p.28) habitat a 10,5.
- Algunos titulos PNG estan rotulados en ingles (Dire Miralis, Royal Ludroth, Lucent Nargacuga, Goldbeard Ceadeus, Baleful Gigginox).
- Sin partes rompibles (las añade el usuario al final). Numero « 102» fijo. Sin PDF de imprenta (se hara al final).

**Why:** el usuario pidio un Gen3 completo nuevo siguiendo Gen1/Gen2; las decisiones dudosas se tomaron por defecto para que el las revise.

**How to apply:** si el usuario pide cambios en Gen3, editar ClaudeGen3.sla (copia de seguridad con fecha antes) o regenerar con los scripts. Decisiones POR DEFECTO pendientes de su revision:
- Bandas: Alatreon y Miralis Funesto = Mundo; Amatsu, Ceadeus, Ceadeus Barba Dorada, Jhen Mohran, Jhen Mohran Sagrado = Ciudad; Lagiacrus del Abismo = 5 estrellas (¿banda?). Todas las estrellas nuevas «a confirmar» (ver ORDEN_Gen3.md §C).
- Titulos con nombre distinto: DeviljhoFeroz, DuramborosOxidado, Lagiacrusmarfil, LagiacrusAbisal, LudrothPurpura, NargacugaVerde, TigrexBruto, UragaanAcero, «Santificado Jhen Mohran», «Baleful Gigginox», además Royal Ludroth, Lucent Nargacuga, Goldbeard Ceadeus, Dire Miralis, BariothArena, BarrothJade (EN o variantes). Ceadeus usa Titulo_Agnaktor.png.
- Miralis Funesto: icono MH4U-Icono_Interrogante.webp.
- Envergadura «[Pendiente]» (no «[PENDIENTE]», no cabe): Pez, Gargwa, Slagtoth, Wroggi.
- Clases nuevas (Leviatán, Wyvern bruto, Wyvern de colmillos) y elementos dudosos (ORDEN_Gen3.md §A.4–5).

Relacionado: [[monsterhunter-reglas]]
