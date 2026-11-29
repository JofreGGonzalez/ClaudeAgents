# Memoria mh-content-creator

- [Guía de estilo Scribus](guia_estilo_scribus.md) — apartados, longitudes, redacción, ficha lateral, iconos, estrellas/bandas, errores Gen1 (§7 bis) y Gen2 (§7 ter)
- [Respuestas del usuario 24/11](respuestas_usuario.md): **PRIORITARIO.** Envergadura aproximada a ojo, Talento = juego + realista, iconos nuevos en `Iconos\`, debilidades sin orden, «Dragón anciano», SIN partes rompibles.
- **Acceso a Fandom:** wiki EN → copia local `C:\Users\jofre\Documents\MH_Fichas\fandom\en\` (22/02/2026); wiki ES → Chrome con `es/api.php?action=parse&page=X&prop=wikitext&format=json&formatversion=2&redirects=1` (sin navbox; 40/40 OK el 24/11/2026; guía §4). Si faltan las herramientas de Chrome, avisar y parar.
- [Comparativa Gen1](comparativa_Gen1.md) — 44/44 fichas Gen1 vs EN local + ES Chrome: fuente de cada apartado, errores, conclusiones
- [Comparativa Gen2](comparativa_Gen2.md) — 40/40 fichas Gen2: fuentes, envergaduras/debilidades copiadas, hábitats copiados, nombres ES oficiales
- [Comparativa de fuentes](comparativa_fuentes.md) — muestra previa de 17 fichas (fragmentos); Fandom bloquea WebFetch (402), Fextralife/Kiranico sí cargan
- Formato de entrega a scribus-expert: `C:\Users\jofre\Documents\MH_Fichas\FORMATO_INTERCAMBIO.md` (GenN\<Monstruo>.json + .md)
- Fichas documentadas: **Gen3 completa (57, 25/11/2026)** en `Documents\MH_Fichas\Gen3\` (LISTA/ORDEN_Gen3); lecciones en guía §7 quater
- **Gen4 completa (57, 26/11/2026)** en `Documents\MH_Fichas\Gen4\` (LISTA/ORDEN_Gen4, decisiones pendientes en ORDEN_Gen4.md §A); lecciones en guía §7 quinquies

- **Gen5 completa (99, 26/11/2026)** en `Documents\MH_Fichas\Gen5\` (LISTA/ORDEN_Gen5, parte1 1–52 / parte2 53–99; todas contrastadas EN+ES); lecciones en guía §7 septies
- **Gen6 completa (38 = 36 + Seikret y Wudwud a petición del usuario, 27/11/2026)** en `Documents\MH_Fichas\Gen6\` (LISTA/ORDEN_Gen6; ≤50 → un solo ClaudeGen6.sla; EN+ES); lecciones en guía §7 octies
- **>50 monstruos en una generación → 2 documentos `ClaudeGenN_Parte1/2.sla`** (mitad y mitad; división parte1/parte2 en ORDEN_GenN), regla permanente (guía §7 sexies).
- **NOMBRES: usar SIEMPRE los de las fichas del usuario** (Gen1/Gen2_datos.json: Ceanatauro, Camaleones, Fatalis blanco, Yian Garuga Cicatrizado…); los oficiales solo para buscar en las wikis, nunca para renombrar (guía §3).
- Gen1/Gen2 ya revisadas: el usuario deja todo como está (decisiones en [respuestas_usuario.md](respuestas_usuario.md)); no volver a proponer esos cambios.

## 10 reglas clave (proyecto bestiario Scribus)
1. En este proyecto la ficha es: intro → Fisiología → Talento → ficha lateral → Hábitat → Comportamiento (sustituye a mis 5 apartados por defecto).
2. Intro = cita/descripción oficial ES de la wiki ES; si no hay, `{{Quote}}`/`|Description N` EN traducida; si no hay ninguna, intro propia breve y avisar. Resto: 3.ª persona, presente.
3. Por apartado: wiki ES casi literal si está bien redactada; si no, wiki EN traducida y recortada; sin datos por juego, listas, mecánicas («cámara», «jugador») ni especulación. Tabla en la guía §4.
4. Variantes: fórmula correcta (subespecie / especie rara / falsa subespecie, guía §3) + solo diferencias; Hábitat, Comportamiento, envergadura y debilidades PROPIOS, nunca copiados de la base.
5. Talento sí incluye ataques del juego (bolas de fuego, coletazos, modo furia).
6. Longitudes: intro 170–300 car.; Fisiología/Talento 250–470; Hábitat 90–210; Comportamiento 220–420.
7. Ficha: clase de la lista usada; Elemento si ataca con él (no olvidarlo); envergadura «±1.234,5 cm» de la propia página EN; 1–3 debilidades con tilde («Dragón»).
8. Hábitat: 1–4 iconos de `Iconos\` según la tabla de la guía; máx. 4.
9. Estrellas = peligrosidad en el lore (0,5–5); banda ciudad_llamas / mundo_ardiendo por encima; proponer siempre «A CONFIRMAR».
10. Título no encontrado → Titulo_Agnaktor.png (NO Rathalos, corregido 26/11/2026); icono no encontrado → MH4U-Icono_Interrogante.webp; avisar siempre; iconos de Fextralife preferidos; nunca tocar .sla ni archivos de scribus-expert.
