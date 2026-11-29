---
name: mh-division-50-monstruos
description: "Si una generación de Monster Hunter supera 50 monstruos, se divide en dos documentos Scribus ClaudeGenN_Parte1/Parte2."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 23efa93c-7bd0-4c55-83c3-5c2cbcb96ddf
  modified: 2026-11-26T17:08:39.843Z
---

Desde Gen5 y para todas las generaciones siguientes: si la lista supera 50 monstruos, se hacen dos documentos Scribus con la mitad de monstruos cada uno, nombrados ClaudeGenN_Parte1.sla y ClaudeGenN_Parte2.sla en el Escritorio. Con 50 o menos, un solo ClaudeGenN.sla.

**Why:** el usuario lo pidió el 26/11/2026; Scribus maneja mal documentos con demasiada información.

**How to apply:** mh-content-creator marca «parte1»/«parte2» en ORDEN_GenN y scribus-expert maqueta cada parte. Ambos agentes lo tienen anotado en su memoria. Ver [[mh-imagenes-faltantes]] y [[mh-apex-frenesi-gen5]].
