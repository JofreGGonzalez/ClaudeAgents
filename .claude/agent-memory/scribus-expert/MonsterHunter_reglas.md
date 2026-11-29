---
name: monsterhunter-reglas
description: Reglas del proyecto Monster Hunter dadas por el usuario (24/11/2026). Organización por generaciones, estrellas y bandas, títulos, iconos y qué no tocar.
metadata:
  type: project
---

# Reglas del proyecto Monster Hunter (confirmadas por el usuario el 24/11/2026)

## Organización de los documentos
- **Siempre un archivo .sla por generación** (`MonsterHunterScribus GenN.sla`). Cada uno contiene los monstruos de esa generación. No se juntan en un único archivo porque Scribus no puede manejar tanta información en un solo documento.
- **Gen1 y Gen2 están COMPLETOS.** Son la referencia de estilo fiable.
- **Gen3 está A MEDIAS.** Sus páginas 1–5 (Rathalos, Apceros, Fatalis, Lao-Shan Lung y Kirin) son monstruos de otras generaciones copiados como plantilla de trabajo. Al completar Gen3, esas páginas se sustituyen por los monstruos de 3.ª generación. **25/11/2026:** generado `Desktop\ClaudeGen3.sla` con las 57 fichas de 3.ª gen. (ver [[monsterhunter-claudegen3]]); el Gen3 original sigue intacto. **26/11/2026:** generado `Desktop\ClaudeGen4.sla` (57 fichas de 4.ª gen. + 4 añadidas = 61, ver [[monsterhunter-claudegen4]]). ClaudeGen3.sla también es ya SOLO LECTURA (añadido a PROTEGIDOS de los scripts).
- **Regla de división (26/11/2026, permanente, de Gen5 en adelante):** si una generación tiene **más de 50 monstruos**, se maqueta en **dos documentos** con la mitad cada uno: `Escritorio\ClaudeGenN_Parte1.sla` y `ClaudeGenN_Parte2.sla`, según la división parte1/parte2 de `ORDEN_GenN.json`. Con 50 o menos, un solo `ClaudeGenN.sla`. Cómo hacerlo: `scripts\combinar_fichas.py --gen N --parte 1|2`, y después `generar`, ajuste y verificación para cada parte. ClaudeGen3 (57) y ClaudeGen4 (61) son anteriores a la regla y quedan en un solo archivo. Gen5 (99) ya va en dos partes (ver [[monsterhunter-claudegen5]]); ClaudeGen4.sla y su backup también son SOLO LECTURA (en PROTEGIDOS).
- Se sigue trabajando con los .sla en el Escritorio y sus rutas relativas (`Monster Hunter/...`). No hay que cambiar esto ni avisar de ello.

## Estrellas de rango = peligrosidad en el lore
- De 0,5 a 5 estrellas según la peligrosidad del monstruo **en el lore** de Monster Hunter (no según su dificultad en el juego). Cuantas más estrellas, más peligroso.
- **Por encima de 5 estrellas** se usa una **banda especial**, en lugar de estrellas:
  - **Banda «Mundo»** (nubes + «Mundo ardiendo»): monstruos capaces de destruir el mundo. Ejemplo: **Fatalis**.
  - **Banda «Ciudad»** (nubes + «CiudadLlamas»): monstruos capaces de destruir una ciudad. Ejemplo: **Teostra**.
- Para un monstruo nuevo, decide el rango por su peligrosidad en el lore, contrastando con los ya maquetados. Si dudas entre dos niveles, o entre 5 estrellas y una banda, pregunta al usuario.

## Títulos (imagen)
- Todos los títulos están en `C:\Users\jofre\Desktop\Monster Hunter\Frames\` (`Titulo_<Nombre>.png`).
- Si no existe el título de un monstruo, usa por defecto **`Frames\Titulo_Agnaktor.png`** y anótalo en el informe de entrega como pendiente. (Confirmado de nuevo el 26/11/2026: el usuario propuso cambiarlo a Titulo_Rathalos.png y lo retiró enseguida. El valor por defecto sigue siendo Agnaktor.)
- Si no existe el icono o la imagen de un monstruo (regla del 26/11/2026, para todas las generaciones futuras), usa **`Monstruos\MH4U-Icono_Interrogante.webp`** y anótalo en el informe.
- No crees títulos nuevos desde el .psd.

## Iconos de monstruos
- Busca los iconos en `C:\Users\jofre\Desktop\Monster Hunter\Monstruos\` **y en todas sus subcarpetas** (búsqueda recursiva). Ahí deberían estar casi todos o todos.
- La resolución baja de algunos iconos **se ignora**. No hay que avisar de ello.
- Los iconos «Interrogante» de Fatalis Carmesí, Fatalis blanco y Laviente se **dejan como están**.

## Decisiones del 24/11/2026
- **Partes rompibles: NO se incluyen en las páginas nuevas.** El usuario las añadirá a mano al final del proyecto.
- En la ficha lateral se escribe **«Dragón anciano»**, con «anciano» en minúscula.
- Las debilidades no tienen un orden específico.
- Para los hábitats nuevos (mar, playa, coral, cueva…), hay iconos en `Monster Hunter\Iconos\` (`wave`, `coral`, `beach`, `cave`, `castle`, `desert`, `land`, `thicket`, `volcano`, `SnowMountain`, `travel`…).

## Elementos que no se tocan
- El número « 102», fijo en todas las páginas, **se deja así** de momento. El usuario lo cambiará al final.
- Gen3 p.11 (Pez): los dos marcos superpuestos **están bien**. No se tocan.

## Destino: imprenta
- El destino final es una **imprenta profesional**. El usuario no conoce los términos técnicos: explícaselos de forma sencilla y propón tú la configuración.
- Pendiente de decidir con el usuario cuándo preparar los archivos de imprenta: sangrado de 3 mm, PDF/X y CMYK. La recomendación es hacerlo al final, sobre copias, y confirmar antes con la imprenta sus requisitos.
