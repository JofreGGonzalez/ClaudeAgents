---
name: guia-estilo-scribus
description: Guía de estilo y extracción para las fichas del bestiario Scribus de Monster Hunter del usuario (apartados, longitudes, redacción, ficha lateral, iconos de hábitat, estrellas/bandas), deducida de las 84 páginas de Gen1+Gen2.
metadata:
  type: project
---

# Guía de estilo: fichas del bestiario Scribus de Monster Hunter

Fuente del análisis (24/11/2026): `C:\Users\jofre\.claude\scribus-expert\analisis\Gen1_datos.json` (44 p.) y `Gen2_datos.json` (40 p.), plantilla `MonsterHunter_plantilla.md` y reglas `agent-memory\scribus-expert\MonsterHunter_reglas.md`.
Verificación contra las wikis: ver [[comparativa-fuentes]], [[comparativa-gen1]] y [[comparativa-gen2]]. Formato de entrega: `C:\Users\jofre\Documents\MH_Fichas\FORMATO_INTERCAMBIO.md`.

**Para este proyecto, la estructura de 5 apartados de mi prompt (DESCRIPCIÓN / FISIOLOGÍA / TALENTO / HÁBITAT / COMPORTAMIENTO) se sustituye por la de la página Scribus:**
Intro (≈ Descripción) → Fisiología → Talento → (ficha lateral) → Hábitat → Comportamiento.

## 1. Apartados, orden y obligatoriedad (análisis local, 84/84 páginas)

| Campo JSON | ¿Siempre? | Qué contiene |
|---|---|---|
| `intro` | sí (84/84) | Entradilla en Blackadder. Casi siempre es la **descripción oficial del juego** (texto del bestiario/cuaderno de caza) traducida. Excepción: Fatalis = poema/canción de la leyenda, centrado. |
| `secciones[0]` «Fisiología» | sí | Aspecto y anatomía: forma corporal, color, piel/escamas/pelaje, cuernos, cola, órganos (saco de fuego…). |
| `secciones[1]` «Talento» | sí | Habilidades y forma de atacar (sí incluye ataques del juego: bolas de fuego, coletazos, golpe de cadera, modo furia, estado «Incandescente»…). En pequeños/pasivos puede ser muy breve («Ningún talento aparente…»). En Felyne/Melynx describe sus oficios (Chef/Camarada Felyne). |
| `ficha` | sí | Clase, Elemento (opcional), Envergadura, Debilidades. |
| `partes_rompibles` | **opcional** (16/84) | Solo imagen MHW existente en `Desktop\Monster Hunter\Debilidades\` (Rathalos, Diablos, Kirin, Kushala_Daora, Teostra); se reutiliza en subespecies/parientes (Rathian y variantes → Rathalos; Lunastra → Teostra). Si no hay imagen → `null`. |
| `habitat.texto` + `habitat.iconos` | sí | 1–4 iconos. |
| `comportamiento` | sí | Temperamento, territorialidad, dieta, manada/líder, reproducción, relaciones con otros monstruos, curiosidades. |

Títulos de sección: siempre exactamente «Fisiología» y «Talento» (único caso distinto: Gen3 «Pez» con «Tipos»).

## 2. Longitudes objetivo (caracteres sin el relleno final de espacios)

Medidas sobre los textos reales y la capacidad de los marcos a 12 pt:

| Apartado | Mín. observado | Típico | Máx. observado | Objetivo para mí |
|---|---|---|---|---|
| Intro | ~125 car. / 20 pal. (Gypceros) | 180–280 car. / 30–45 pal. | ~420 car. / 65 pal. (Rathian Dorado, Lao-Shan Pálido) | **170–300 car.** |
| Fisiología | ~120 car. / 22 pal. (Genprey) | 300–450 car. / 50–75 pal. | ~560 car. / 95 pal. (Monoblos) | **300–470 car.** |
| Talento | ~100 car. / 15 pal. (Bullfango) | 250–450 car. / 45–70 pal. | ~520 car. / 85 pal. (Felyne, Melynx) | **250–470 car.** |
| Hábitat | ~55 car. / 7 pal. (Cephalos) | 90–200 car. / 15–30 pal. | ~260 car. / 40 pal. (Ioprey, Fatalis blanco) | **90–210 car.** (marco de 49,6 mm de ancho con iconos debajo) |
| Comportamiento | ~105 car. / 17 pal. (Cephadrome) | 220–380 car. / 40–60 pal. | ~470 car. / 70 pal. (Yian Kut-Ku, Hornetaur) | **220–420 car.** |

Capacidad aproximada: sección ≈ 80 car./línea × 5 líneas (28 mm) a 12 pt; comportamiento ≈ 55 car./línea × 7 líneas; hábitat ≈ 40 car./línea × 4–5 líneas antes de los iconos. Si me paso, el usuario baja a 11 pt o alarga marcos (lo hace scribus-expert); mejor no pasarse.

## 3. Reglas de redacción (deducidas del análisis local)

- **Tercera persona, presente de indicativo**, registro divulgativo-enciclopédico. Alterna plural de especie («Son grandes wyverns…», «Los Rathalos acechan…») y singular («Es un wyvern…», «Posee…»), con sujeto a menudo omitido.
- La **intro** conserva el tono de la descripción oficial: puede llevar apelativos, comillas («"Reyes de los Cielos"»), segunda persona o exclamaciones del texto del juego («¡ten cuidado!», «Acérquese con precaución…», «Asegúrate de…»). En el resto de apartados no hay segunda persona; se habla de «el cazador / los cazadores».
- Fisiología: abre con fórmula de tipo («Son grandes wyverns bípedos con…», «Es un wyvern…», «Posee la apariencia de…») o con comparación con un animal real («parecidos a ciervos», «se asemeja a un gorila», «recuerdan a los mandriles», «parecido a un unicornio»). Luego color, piel, cabeza/cuernos, extremidades, cola, órganos.
- **Subespecies/variantes** — las fórmulas son **traducciones de la frase inicial de la wiki EN** (comprobado en las 44 de Gen1, ver [[comparativa-gen1]]); usar la que corresponda al tipo real:
  - Subespecie: «Es una subespecie de X, por lo tanto, comparte casi todas sus características.» (EN «is a Subspecies of X, and thus, it shares almost all…»).
  - **Especie rara** (Rathalos Plateado, Rathian Dorada): «Es una especie rara de X; conserva las características típicas de la especie.» (EN «As a rare species, retains the standard characteristics…»). No llamarla «subespecie».
  - Misma estructura, otro color: «Tiene una estructura corporal idéntica a la del X común.»
  - Falsa subespecie (Diablos Negra, Gravios Negro, Lao-Shan Gris): «A pesar de su reputación como subespecie, es en realidad un X común…».
  - Mutante/«Deviant» (Yian Garuga Cíclope): «Es prácticamente idéntico al X común…».
  Después, solo las diferencias (color, tamaño, fuerza, ataques nuevos). Se usa «X común», «su pariente», «su contraparte», «la especie común». No es obligatorio abrir con fórmula (YKK Azul y Gypceros Morado empiezan directamente por las diferencias).
- **Subespecies: Hábitat y Comportamiento propios.** En Gen1 el usuario copió el hábitat de la especie base en 12 casos aunque las wikis tienen texto propio (p. ej. Rathian Rosa «prefiere zonas tropicales», Rathalos Celeste «con su pareja rosada en zonas templadas»). Para fichas nuevas: buscar siempre el apartado propio de la subespecie; solo si no aporta nada, reutilizar el de la base y decirlo en el .md.
- Talento: ataques físicos (embestidas, coletazos, mordiscos, golpe de cadera, cargas), elementales (bolas de fuego, chorros de agua, rayos), estados (veneno, parálisis, sueño, plaga de hielo), movilidad (vuelo, excavar, nadar en arena), sentidos y estados especiales (modo furia, «Incandescente»). Se admite el vocabulario del juego.
- Hábitat: 1–2 frases: tipos de entorno + a veces la razón (adaptación, alimento) o un lugar con nombre (Castillo Schrade, Cinturón Volcánico, Cimas Árticas, torres antiguas). Fórmulas: «Se han avistado… en diversos entornos, desde… hasta…», «Habitan exclusivamente en…», «Prefieren…, pero también…».
- Comportamiento: temperamento (dócil/agresivo/territorial/tímido), caza y dieta, organización (manada, líder alfa: Velocidrome, Gendrome, Iodrome, Blangonga, Bulldrome, Rey Shakalaka, Reina vespoide), reproducción y época de celo, relaciones (pareja Rathalos–Rathian, Teostra–Lunastra «Vínculo», Rajang caza Kirin), reacción ante amenazas. Se aceptan notas útiles para el cazador (p. ej. envenenar a los neopterones para conservar sus materiales).
- **NOMBRES (decisión del usuario, 24/11/2026): usar SIEMPRE el nombre que figura en las fichas del usuario** (`nombre` y textos de Gen1_datos.json / Gen2_datos.json), nunca renombrar al oficial. Ejemplos que se quedan así: Rathalos Celeste/Plateado, Rathian Rosa/Dorada (tal como esté en su ficha), Diablos Negra, Gravios Negro, Lao-Shan Lung Pálido, Yian Garuga Cicatrizado, Fatalis Carmesí/blanco, Ceanatauro, Hermitauro, Gran Insecto Trueno, Giádromo, Camaleones, Hipnocatrice, Reina vespoide, Rey Shakalaka, Kushala Daora oxidado, Rajang furioso, Congalala Esmeralda, Blangonga Cobre, Daimyo Ciruela, Ceanataur Shogun de Terra. Los nombres oficiales ES/EN sirven **solo como referencia para buscar en las wikis**. Al hacer referencia a un monstruo ya fichado, usar su nombre de ficha. Para Gen3+ (sin ficha del usuario) usar el nombre de la wiki ES si existe y anotar el EN.
- Plurales: «los Rathalos», «Felynes», «Velocipreyes», «wyverns». Clases en minúscula dentro del texto (wyvern volador, dragón anciano), aunque «Dragón Anciano»/«Wyverns Voladores» aparecen a veces con mayúscula.
- Términos recurrentes: wyvern (volador/ave/nadador/rocoso/serpiente), Dragón Anciano, bestia con colmillos, neopterón, carapaceon, lynian, Gremio, cazador, subespecie, especie común, contraparte, macho alfa, manada, saco de fuego/llamas/agua/truenos, bolas de fuego, coletazo, embestida, golpe de cadera, modo furia/enfurecido, plaga de hielo/dragón, parálisis, veneno, gas somnífero, rugido, territorial, dócil.
- **No copiar las erratas** del usuario (ej.: «Sn grandes wyverns», «Levan», «As muy territorial», «Dragon» sin tilde, «capazes», «±1991.11 cm»). Redactar en español correcto.
- **No duplicar textos entre fichas** salvo que sea deliberado (el usuario repite hábitat entre especie y subespecie: Diablos/Diablos Negra, Gravios/Gravios Negro). Errores detectados a evitar: intro de Plesioth = intro de Rathalos; hábitat de Yian Garuga Cicatrizado = texto de Yian Kut-Ku.

## 4. Cómo elige la fuente (verificado en las 44 fichas Gen1 con EN local + ES por Chrome, ver [[comparativa-gen1]]; muestra previa en [[comparativa-fuentes]])

**Procedimiento por apartado (deducido de Gen1):**
| Apartado | Orden de búsqueda | Qué hizo el usuario en Gen1 |
|---|---|---|
| Intro | 1) cita de cabecera ES («“…„»); 2) «Descripción en el juego» ES (la más reciente y completa: MH4U/MHGen/MH3U/MHGU); 3) `{{Quote}}` de cabecera EN o `\|Description N =` EN (MHW, Rise/Sunbreak, MHST2, Frontier G) traducida | ~16 ES literal, ~27 EN traducida |
| Fisiología | ES Apariencia/Fisiología si describe bien; si no, EN Physiology; fusionar si cada una aporta un rasgo | ~18 ES, ~17 EN, resto fusión |
| Talento | ES «Combate» (grandes) / EN Abilities (pequeños y algunos grandes); se puede anteponer 1 frase EN | ES Combate literal en 18 |
| Hábitat | EN Habitat o 1.ª frase de ES Ecología | corto, 1–2 frases |
| Comportamiento | EN Behavior + 1 frase de ES Ecología (dieta, líder, pareja) | mayoría EN |
| Envergadura | `\|Monster Size` del infobox EN (coronas, mín./máx.) | 42/44 = EN |
| Debilidades | EN «Weakest to» + infobox ES «Débil a»; quedarse con las 2–3 que coincidan | mezcla |

Para buscar la intro en la copia EN: `Grep "^\|Description \d+ " <página>.wiki` lista las descripciones de todas las entregas; `^\{\{Quote` la cita de cabecera. Las ES traen «Descripción en el juego» por entrega en el texto de Chrome.
Para localizar los apartados EN de un monstruo grande sin leer toda la página: `Grep "^==[^=]|Monster Size|Weakest to|^\|Element|^\{\{Quote|^\|Description \d+ *="` y luego `Read` solo de Physiology a Habitat.

**Confirmado en Gen2 (40 fichas, [[comparativa-gen2]]):** mismo reparto por apartado. Diferencias: en Gen2 la intro sale más de la ES (23/40), casi siempre de la **desc. MHF2/MHFU en español** o de la cita de cabecera ES; la EN se usa cuando la ES no tiene texto (Frontier, MH Stories 2, MHW). Si no hay descripción oficial en ninguna wiki (Kushala Oxidado, Blangonga Cobre, Laviente), el usuario redacta una intro propia breve: hacerlo igual, sin inventar apelativos, y avisarlo en el .md.

**Lectura de la wiki ES (método preferido desde el 24/11/2026):** en Chrome, `navigate` a `https://monsterhunter.fandom.com/es/api.php?action=parse&page=<Nombre_con_guiones>&prop=wikitext&format=json&formatversion=2&redirects=1` y `get_page_text`. Da el wikitexto completo (infobox con tamaño/debilidades, Apariencia, Ecología/Información, Combate, Descripción en el juego, Notas) sin la navbox final (~3.000 tokens menos por página) y sigue redirecciones. Probado 40/40 sin fallos. La página normal `/es/wiki/<Nombre>` sigue sirviendo si la API fallara.


- No hay una fuente única: **cada apartado sale de una u otra wiki**, a veces casi literal.
- **Wiki ES** (monsterhunter.fandom.com/es): el usuario la copia casi literal cuando tiene un texto propio bien redactado (Fisiología de Khezu, Gravios, Kirin, Fatalis, Rathalos Celeste). En subespecies antepone la frase inicial de la EN traducida («Es una subespecie de…», ver §3).
- **Wiki EN** (monsterhunter.fandom.com/wiki): traducción fiel y algo recortada (Rathalos Fisiología/Comportamiento, Diablos Hábitat, Teostra, Tigrex, Laviente, Kushala Daora). Recorta subordinadas («…safe from scavengers…» desaparece) y omite listas de juegos, mecánicas de cada entrega y especulación.
- **Intro**: descripción oficial del juego (la que la wiki cita arriba de la página), traducida (Rathalos «Terribles wyverns llamados "Reyes de los Cielos"…», Felyne «Aunque suelen ser dóciles, atacan si se les provoca…»).
- Criterio para mí: por apartado, coger la versión ES si es completa y está bien escrita; si no, traducir la EN; se puede fusionar (añadir de la otra wiki un dato que falta). Anotar en el .md de entrega qué fuente usé en cada apartado.

## 5. Ficha lateral

- `clase` (valores usados): Wyvern volador · Wyvern ave · Wyvern nadador · Wyvern rocoso · Wyvern serpiente · Bestia con colmillos · Carapaceon · Neopterón · Lynian · Herbívoro · Dragón Anciano · Dragón serpiente (Laviente). Herbívoros llevan `clase_icono: "green-tea"`; peces en Gen3 `dead-fish`. Para clases nuevas de Gen3+ (Leviatán, Wyvern colmilludo, Wyvern de colmillo…), usar la traducción de la wiki ES y avisar en el .md.
- `elementos`: solo si el monstruo ataca con elemento: Fuego, Agua, Trueno, Hielo, Dragón (nombres exactos; hay icono para Veneno pero no se usa como elemento). Lista vacía si no tiene. Máx. 2 en la práctica.
- `envergadura`: cadenas «±1.140,6 cm» (signo ±, punto de millares, coma decimal, espacio y «cm»). 2 valores (mín./máx., llevan coronas) en monstruos grandes; 1 valor en pequeños y en dragones ancianos/únicos. **Fuente principal: `|Monster Size` del infobox de la wiki EN** (coincide en 42/44 de Gen1; Rathalos 1140.6/2248.6, Diablos Negra 1865.66/2930.3); la ES suele dar lo mismo. Ordenar mín. → máx. Si EN, ES y Fextralife difieren, aplicar la regla del usuario (valor aproximado coherente con el rango, ver [[respuestas-usuario-2026-11-24]]) y anotarlo. Errores del usuario a no repetir: «±1991.11», «±2.125.3», «±1154,9», «±1.849,6cm», «±1.221.2». En Gen2 el usuario tomó a veces la cifra ES (Rajang, Bulldrome, Giadrome, Vespoid Reina) y puso valores a ojo cuando la EN dice «Small» (Conga ±300, Popo ±350, Rey Shakalaka ±150).
- Debilidades de subespecies: tomar las **suyas**, no las de la base (YKK Azul = Agua/Trueno, no Agua/Hielo). Dragones/variantes con 2 debilidades claras en EN y ES: poner las 2 (Rathian Dorada Trueno/Agua, Lao-Shan Gris Dragón/Fuego, Fatalis Carmesí Dragón/Hielo).
- `clase`: Basarios, Gravios y Gravios Negro llevan «Wyvern rocoso» (título EN «Rock Wyvern»; la clase oficial es Wyvern volador): decisión del usuario, se mantiene. Escribir siempre **«Dragón anciano»** (decisión del usuario en [[respuestas-usuario-2026-11-24]]; en Gen1 hay mezcla de mayúsculas).
- `debilidades`: Fuego, Agua, Trueno, Hielo, Dragón, Veneno o «Ninguna». 1–3 normalmente (las de 2–3 estrellas de la wiki); pequeños: a veces las 4 elementales. Ordenar de más a menos eficaz. Siempre «Dragón» con tilde.
- Cabe ~13 párrafos: no más de 2 elementos + 2 envergaduras + 3 debilidades.

## 6. Iconos de hábitat (`Desktop\Monster Hunter\Iconos\`, nombre sin extensión; máx. 4)

Deducido viendo las imágenes y cruzando con el texto de hábitat de cada ficha:

| Icono | Imagen | Uso observado |
|---|---|---|
| `lakeRound` | lago con montañas verdes y sol | bosques y colinas templados, zonas boscosas, lagos (el más usado) |
| `rain` | hojas de selva con lluvia | selva/jungla húmeda, pantano húmedo |
| `thicket` | maraña de lianas y troncos | jungla densa, selva |
| `creature` | ojos entre follaje | selva/jungla con depredadores (raptores, Khezu, Chameleos) |
| `travelRedondo` | árboles grandes con lianas | bosque/selva tropical (Yian Kut-Ku, Congalala, Daimyo, Yian Garuga) |
| `forest` | bosque gris-verdoso apagado | pantano (Basarios, Gravios, Congalala, Gran Insecto Trueno) |
| `eyes` | muchos ojos en la noche | bosque oscuro/nocturno (Nargacuga) |
| `desertRound` | dunas con árboles secos | desierto arenoso |
| `canyon1`, `canyon22`, `canyon`, `canyon2` | cañones rojizos | desierto rocoso/cañón (Gen1 `canyon1`; Gen2 `canyon22` = desierto) |
| `volcanic` / `volcano` / `volcano2` / `volcanicFondo` | volcanes y lava | volcán (Gen1 grandes wyverns `volcanic`; Gen2 `volcano`; `volcano2` isla volcánica/lagos de lava: Laviente, Lavasioth) |
| `mountains` | picos nevados azules | montañas nevadas/frías (Gen2) y colinas (Gen1 Rathalos) |
| `SnowMountainRedondo` | montaña nevada con abetos | zonas frías, tundra, polar |
| `mountain` | montaña marrón con vegetación | regiones montañosas templadas |
| `wave` | ola | mar, grandes masas de agua |
| `cave` | cueva | cuevas (no usado ni en el Shogun Ceanataur, que vive en cuevas: proponerlo) |
| `castle` | castillo | castillos, fortalezas, ciudades/bases atacadas |
| `tower` | torre | torres antiguas |

Otros archivos existentes sin uso en Gen1/2: desert, land, lake, beach, coral, SnowMountain, travel, TribalFlames. Para hábitats nuevos de Gen3 (mar profundo, islas, bosque inundado) pueden servir `wave`, `coral`, `beach`, `lake` (proponer y avisar).

## 7. Estrellas y bandas (análisis local + reglas del usuario)

Estrellas = peligrosidad en el lore (no dificultad). Escala observada:
- 0,5: herbívoros (Apceros, Aptonoth, Kelbi, Mosswine, Anteka, Popo), Felyne, Melynx, Hornetaur, Vespoid, Gran Insecto Trueno.
- 1: pequeños carnívoros y alfas débiles (Velociprey, Genprey, Ioprey, Giaprey, Bullfango, Cephalos, Blango, Conga, Hermitaur, Ceanataur, Remobra, Shakalaka, Velocidrome, Iodrome).
- 2: Gendrome, Giádromo, Bulldrome, Congalala (+Esmeralda), Rey Shakalaka.
- 2,5: Basarios, Gypceros (+Morado), Blangonga (+Cobre), Daimyo Hermitaur.
- 3: Cephadrome, Gravios (+Negro), Khezu (+Rojo), Yian Kut-Ku (+Azul), Shogun Ceanataur (+Terra), Hipnocatrice, Daimyo Ciruela, Reina vespoide.
- 3,5: Plesioth (+Verde), Yian Garuga. 4: Monoblos (+Blanco), Yian Garuga Cicatrizado, Lavasioth. 4,5: Diablos, Diablos Negra, Nargacuga.
- 5: Rathalos, Rathian y sus variantes, Tigrex, Rajang (+furioso), Akantor, Ukanlos, Kirin, Chameleos, Laviente.
- Banda «ciudad_llamas» (estrellas 0): Lao-Shan Lung (+Pálido), Shen Gaoren, Kushala Daora (+oxidado), Teostra, Lunastra, Yama Tsukami.
- Banda «mundo_ardiendo» (estrellas 0): Fatalis, Fatalis Carmesí, Fatalis blanco.
- Subespecies: normalmente igual que la especie base (a veces +0,5). Dragones ancianos no siempre llevan banda (Kirin, Chameleos = 5).
- Para Gen3+: proponer siempre y marcar «A CONFIRMAR» en el .md; si dudo entre 5 y banda, preguntar.

## 7 bis. Errores a evitar (detectados en Gen1, 24/11/2026)

- Pegar la intro o el hábitat de otro monstruo (Plesioth ← intro de Rathalos; Yian Garuga Cicatrizado ← hábitat de Yian Kut-Ku). Comprobar que el nombre del texto es el del monstruo.
- Duplicar una frase entre Fisiología y Comportamiento (Hornetaur).
- Talento que en realidad es temperamento (Mosswine) o mecánica de juego (Kelbi «salta 4 veces»; Fatalis Carmesí «requiriendo ataques a las piernas»). Talento = ataques/mecánicas del juego + explicación biológica (regla del usuario), pero nunca consejos al jugador («ataca las piernas», «usa bombas sónicas»).
- Contradicciones entre wikis sin resolver: elegir una o presentarlas como hipótesis (Gravios Negro: EN «alteración química por temperatura» vs ES «quemaduras por lava»; Khezu: «asexual» ES vs «hermafrodita» EN/Notas ES; presas de Ioprey/Iodrome: EN Aptonoth, ES Apceros/Slagtoth).
- Clasificar mal el tipo de variante (Rathalos Plateado es especie rara). Identificar bien el monstruo (el «Yian Garuga Cicatrizado» de Gen1 es el Deadeye/Cíclope de MHGen, no el «Scarred» de MHW:I).
- Copiar datos no oficiales de las Notas ES (p. ej. «el Khezu Rojo es la forma normal y el blanco una mutación albina»): son de la comunidad.
- Wiki ES leída por Chrome: la palabra «negro» puede salir cifrada («Wnpax», «Izbmj»); no copiar palabras raras sin comprobarlas.
- Nombres oficiales ES de Gen1, **solo como referencia de búsqueda** (no renombrar; ver §3): Lao-Shan Lung Gris (= Pálido del usuario), Yian Garuga Cíclope (= Cicatrizado), Musgorrino (= Mosswine), Diablos Negra. **Decidido por el usuario (24/11/2026):** nombres de Gen1 y el «Yian Garuga Cicatrizado» (identificación y ubicación en Gen1) se quedan como están.

## 7 ter. Errores a evitar (nuevos en Gen2, 24/11/2026; detalle en [[comparativa-gen2]])

- **Envergadura copiada de otro monstruo**: comprobar siempre el `|Monster Size` de la propia página (Gran Insecto Trueno llevaba la del Anteka; Kushala Oxidado y Rajang furioso, la de su especie base). Si la EN no da tamaño («Small», «N/A»), decirlo en el .md; no copiar el de un pariente. Ojo: la infobox ES puede tener cifras copiadas de otra página (Vespoid Reina = Shogun Ceanataur).
- **Debilidades de variantes**: tomar las de su página (Kushala Oxidado = Agua/Dragón, no las del Kushala). No poner «Veneno» como debilidad elemental de dragones ancianos salvo que el usuario lo pida.
- **Elemento olvidado**: si EN y ES dan elemento y el monstruo ataca con él (Blango, Blangonga: Hielo), ponerlo. Si solo depende de la comida o del terreno (Congalala, Tigrex), dejarlo vacío y avisar.
- **Hábitat copiado** de la especie base o de un pariente (Rey Shakalaka, Congalala Esmeralda, Rajang furioso, Shogun Terra): escribir el propio aunque se parezca; revisar que no contradiga el Comportamiento.
- **Restos de juego o 2.ª persona fuera de la intro**: «cámara», «jugador», «tened cuidado», «puedes encontrarlos», «semi-jefe», «hay quien recomienda envenenarlo».
- **Hechos sin fuente**: no añadir conductas que no estén en EN/ES (parasitismo de cría del Yian Garuga, Reina alimentada por obreras, «trampa de choque natural», «ha evolucionado»). Si son de la comunidad, marcarlos como hipótesis.
- **Fórmula de variante**: subespecie ≠ especie rara ≠ falsa subespecie (Daimyo Morado es subespecie; Shogun Terra es «considerado subespecie por el Gremio, pero misma especie»). La fórmula va siempre al principio.
- **Duplicar la misma idea en dos apartados** (Hábitat/Comportamiento del Kushala; Talento/Comportamiento de Ceanataur, Remobra, Shakalaka, Congalala Esmeralda): cada dato en un solo apartado.
- Tildes: «Dragón» siempre con tilde, también en la lista de debilidades.
- Nombres oficiales ES de Gen2, **solo para buscar en las wikis** (no renombrar; se usan los del usuario, ver §3): Ceanataur (= Ceanatauro), Hermitaur (= Hermitauro), Gran Insectrueno (= Gran Insecto Trueno), Giadrome (= Giádromo), Chameleos (= Camaleones), Fatalis Ancestral (= Fatalis blanco), Rajang Rabioso (= Rajang furioso), Hypnocatrice (= Hipnocatrice), Daimyo Hermitaur Morado (= Daimyo Ciruela), Shogun Ceanataur Terra (= Ceanataur Shogun de Terra), Vespoid Reina (= Reina vespoide).
- **Decisiones del usuario sobre Gen2 (24/11/2026): se deja todo como está** en sus fichas: envergaduras (incluidas las copiadas o a ojo), elementos (Blango/Blangonga sin Hielo, Congalala sin elemento), generaciones (Giaprey, Yian Garuga y Laviente en Gen2), clase «Dragón serpiente» de Laviente, explicación de la flotación del Yama Tsukami y datos sin fuente. No proponer cambiarlos en las fichas existentes; las reglas de esta sección se aplican solo a fichas nuevas.

## 7 quater. Aprendido al hacer Gen3 (25/11/2026, 57 fichas en `Documents\MH_Fichas\Gen3\`)

- Clases nuevas usadas (pendientes de confirmar): «Leviatán», «Wyvern bruto», «Wyvern de colmillos»; Gargwa = «Wyvern ave» (la infobox ES dice Herbívoro).
- Infoboxes ES con erratas copiadas de otra página (nombre ES de Barroth Esmeralda = «Barioth Arenoso», Lagiacrus del Abismo = «Marmóreo», Zinogre Estigio = «Zinogre»; tamaño del Gargwa = el del Epioth). Comprobar siempre.
- Envergaduras mínimas de ejemplares enanos de evento (Uragaan 410, Qurupeco Carmesí 347) o absurdas (Lagombi 214): poner solo el máximo y avisar.
- Muchos títulos PNG de Gen3 llevan un nombre distinto del oficial ES (Feroz, Oxidado, marfil, Abisal, Purpura, Verde, Bruto, Acero, Santificado, nombres EN): usar el nombre ES en `nombre`, el PNG existente y avisar.
- Iconos de Gen3: no hay `mhw-*` de Fextralife en disco; tomar `icono_preferido` de `MonsterHunter_imagenes.csv` (columna 4).
- La pestaña de Chrome se pierde entre sesiones: volver a llamar a `tabs_context_mcp` si «Tab is not in group».

## 7 quinquies. Aprendido al hacer Gen4 (25–26/11/2026, 57 fichas en `Documents\MH_Fichas\Gen4\`)

- Lista ES de una generación: `es/api.php?action=query&list=categorymembers&cmtitle=Categoría:Monstruos_de_Cuarta_Generación&cmlimit=200&format=json&formatversion=2` da todos los nombres ES de golpe (incluye intrusos: Nef-Garmat de MH Explore, Yian Garuga Cíclope ya en Gen1).
- Mutantes (EN «Deviant», MHGen/MHGU): fórmula «Es prácticamente idéntico al X común…»; casi nunca tienen apartado Habitat/Behavior en la EN ni descripción ES del juego (las de MHGU salen «(?)»): intro = desc. EN traducida; hábitat a partir de la infobox; comportamiento corto (licencia especial del Gremio + desc.).
- La EN copia a veces el `Monster Size` de la especie base en subespecies (Tetsucabra Berserker, Seltas Sílice, Kirin Boreal): comparar siempre con la base y con la ES.
- Clases nuevas usadas: «Anfibio», «Temnoceran» (la ES no lo traduce), «???» (Gore Magala). Virus del Gore Magala: EN Frenzy = ES «Cólera»; usé «virus del Frenesí» (a confirmar).
- Iconos: el CSV marca como preferido el pack de fan AthemWulf en Gore Magala/Nerscylla; usar el `MHWilds-*` del DB. Dalamadur/Shah: solo icono «-Head». `MHRise-Crimson_Glow_Valstrax` es la variante Carmesí, no el Valstrax.
- Títulos: muchos de mutantes son traducciones del EN (Rey Aterrador, Garra sombría…), uno con espacio antes de «.png» (Zinogre Señor del Trueno). Faltan Diablos Sanguinario y Fulmen Astalos.
- Error propio a vigilar: no rellenar `partes_rompibles` aunque exista la imagen de la especie base (casi lo hice con Kirin Boreal).

## 7 sexies. División en documentos (regla permanente del usuario, 26/11/2026; Gen5 y siguientes)

- Si la lista de una generación tiene **más de 50 monstruos**, se divide en **dos documentos Scribus** con la mitad cada uno: `ClaudeGenN_Parte1.sla` y `ClaudeGenN_Parte2.sla` (N = nº de generación). Con 50 o menos, un solo documento (`ClaudeGenN.sla`).
- `ORDEN_GenN.json/.md` lleva la división «parte1»/«parte2», con nº de páginas casi igual, cortando en un punto lógico del orden (grupo o juego), y cada ficha marcada con su parte. Avisarlo en el informe para scribus-expert.
- Ya no se para la investigación por el tamaño de la lista (la regla antigua de «parar si >100» queda sustituida).

## 7 septies. Aprendido al hacer Gen5 (26/11/2026, 99 fichas en `Documents\MH_Fichas\Gen5\`, 2 partes)

- La Monster List EN (copia local) ya trae los 6 Apex de Rise como entradas propias; «Apex State» (MH4U) y «Frenzied» NO tienen página. No confundirlos (el coordinador lo confundió una vez).
- Categoría ES de 5.ª gen.: `Categoría:Monstruos_de_Quinta_Generación` (incluye Felyne; no incluye Espinas ni Canyne/Líder Gajalaka, que no tienen página ES).
- Clases nuevas: «Dracoalado» (Wingdrake), «Relicto» (Leshen). Gajau = «Pez» + `dead-fish`.
- Elevados (Risen) y Apex: fórmula de variante; conducta común en las páginas EN `Risen Elder Dragons.wiki` y `Apex Monsters (MHRise).wiki`.
- Muchos pequeños de MHW/Rise tienen «Small» sin cifra y variantes de MHWI «Large» → envergadura vacía. Varias variantes repiten cifras de la base (comprobar).
- Los títulos de Gen5 existen casi todos (el usuario ya los tenía); icono que faltó: Canyne.
- Chrome puede desconectarse a mitad de tarea: tras 2–3 fallos, seguir con la EN y marcar cada .md «PENDIENTE DE CONTRASTAR CON LA WIKI ES»; al revisar después, añadir al .md «Cambios tras contrastar con la ES».
- Wiki ES de Gen5: muchas páginas de variantes de Sunbreak están vacías («TBA»: Elevados, Mizutsune Violeta/Apex, Malzeno Primordial). Nombres oficiales ES útiles: Bloodening = «Sanguinación», Bloodblight = «plaga sangrienta», Yawning Abyss = «Abismo Cavernoso», Gorge = «Garganta», Scarred Yian Garuga = «Yian Garuga Naevus», Crimson Glow = «brillo carmesí».

## 7 octies. Gen6 (Wilds), preparación (27/11/2026)

- La Monster List EN «Sixth Generation» solo trae los 36 monstruos nuevos de Wilds; los que regresan (Lagiacrus, Mizutsune, Seregios, Gogmazios, Nerscylla…) ya están fichados en Gen1–Gen4. Los Arquitemplados no tienen página propia.
- Los 36 títulos existen (los de los Guardianes tienen nombres irregulares, ver LISTA_Gen6). Los iconos están todos en `monster-hunter-DB-master\icons\MHWilds-*` (Kranodath = «Karanodath»).
- Si Chrome está desconectado al empezar, se para antes de redactar y el estado queda en LISTA_GenN.md (instrucción del coordinador).
- La wiki EN también se puede leer en vivo por Chrome con `monsterhunter.fandom.com/api.php?action=parse&page=Monster_List&prop=sections` y luego `&section=N&prop=wikitext`, para comprobar si hay monstruos nuevos posteriores a la copia local.
- Categoría ES: `Categoría:Monstruos_de_Sexta_Generación`. Incluye Seikret y Wudwud (no están en la Monster List EN) y no incluye el Omega Planetes (sin página ES). Páginas ES casi vacías: Chatacabra y Doshaguma.
- Nombres oficiales ES: los Guardianes son «X Guardián» (Arkveld Guardián, Rathalos Guardián…); «Larva/Cría de Nerscylla»; las regiones son Llanos Barlovento, Bosque Escarlata, Cuenca Oleosa, Acantilados del Témpano y Ruinas de Wyveria; Dragontorch = «Tea Dracónida»; Wylk = «wylact»; Firespring = «fuente ígnea»; Sandtide = «marea de arena»; Downpour = «aguacero»; chainblades = «cadenáculos».
- Clases nuevas: «Constructo» (Construct) y «Cefalópodo» (Cephalopod). Fórmula de los Guardianes: «Es un constructo creado a imagen del X, por lo que…».
- Las infoboxes ES de Wilds no dan tamaños: la envergadura sale siempre de la EN. Los pequeños no tienen debilidades en ninguna de las dos wikis.

## 8. Títulos e iconos de monstruo

- Título: `Monster Hunter/Frames/Titulo_<Nombre>.png` (nombres con y sin espacios: `Titulo_RathalosCeleste.png`, `Titulo_Daimyo Hermitaur.png`). **Si no existe → `Titulo_Agnaktor.png`** y avisar (el usuario descartó usar Titulo_Rathalos.png, 26/11/2026). **Si falta el icono → `Monstruos/MH4U-Icono_Interrogante.webp`** y avisar.
- Icono: buscar recursivamente en `Desktop\Monster Hunter\Monstruos\`. Procedencia por el nombre de archivo (deducción): `mhw-*/mhwi-*_icon.png` = Fextralife (comprobado con Rathalos: `Mhw-rathalos_icon.png`); `MH4U-/MHFU-/MH3U-/MHGen-Icono_*.webp` = wiki ES; `FUIOS-*_Icon.png` = wiki EN; `PNG - MHWilds-Monster-Icons-by_AthemWulf` = pack de fan; `monster-hunter-DB-master/icons` = base de datos de GitHub. Preferencia del usuario: el de mejor resolución (Fextralife si existe).

## 9. Ejemplos reales del usuario (modelo; citados de los JSON, sin relleno de espacios)

**Rathalos (Gen1 p.1) — wyvern grande, fuente EN traducida, 5 estrellas**
- Intro: «Terribles wyverns llamados "Reyes de los Cielos". Junto con los Rathians, conquistan amplios territorios alrededor de sus nidos. Los Rathalos descienden sobre los invasores desde el cielo, atacando con garras venenosas y aliento de fuego.»
- Comportamiento: «Son monstruos muy territoriales. Ahuyentarán o intentarán matar a cualquier monstruo que pueda suponer una amenaza para su territorio. Durante la caza, los Rathalos acechan a sus presas desde el aire antes de lanzarse en picado para matarlas. Una vez que las han abatido, se las llevan para comerlas en privado.»
- Ficha: Wyvern volador · Fuego · ±1.140,6 cm / ±2.248,6 cm · Dragón, Trueno · iconos mountains, volcanic, lakeRound, rain.

**Rathalos Celeste (Gen1 p.31) — subespecie, fuente ES con fórmula propia**
- Fisiología: «Es una subespecie de Rathalos, por lo tanto, comparte casi todas sus características. Se diferencia de él por sus escamas azules como el cielo, aunque también posee partes gris oscuro y membranas alares de color verde lima. El aguijón de la punta de su cola es rojo y sus ojos son magenta.»

**Kelbi (Gen1 p.10) — monstruo pequeño, 0,5 estrellas, herbívoro**
- Intro: «Pequeños herbívoros conocidos por su comportamiento apacible y las propiedades medicinales de sus cuernos. Quienes deseen cosechar un cuerno deben atacarlos a la cabeza.»
- Talento: «Sus cuernos se utilizan en medicina y se dice que curan muchas enfermedades. Evitan el peligro huyendo al detectar el mínimo peligro.»
- Hábitat: «Prosperan donde hay pasto, habitan principalmente zonas boscosas, junglas y pantanos.» · Ficha: Herbívoro (green-tea) · ±236,15 cm · Fuego, Agua, Trueno, Hielo.
