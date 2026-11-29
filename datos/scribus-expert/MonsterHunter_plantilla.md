# Ficha de plantilla: «MonsterHunterScribus» (bestiario de Monster Hunter)

Análisis hecho el 23/11/2026 sobre (solo lectura, sin modificar):

| Documento | Páginas | Marcos | Última modificación | Notas |
|---|---|---|---|---|
| `C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla` | 44 | 2034 | 07/02/2026 | Existe PDF `...Gen1.pdf` (67 MB, 03/02/2026, **anterior** al .sla: puede no coincidir al 100 %) |
| `C:\Users\jofre\Desktop\MonsterHunterScribus Gen2.sla` | 40 | 1811 | 09/02/2026 | Sin PDF |
| `C:\Users\jofre\Desktop\MonsterHunterScribus Gen3.sla` | 14 | 616 | 22/02/2026 | En curso. Ignorar `Gen3_autosave_*.sla` |

Todo es **Scribus 1.6.5** (`<SCRIBUSUTF8NEW Version="1.6.5">`).
Datos completos por página y marco: `C:\Users\jofre\.claude\scribus-expert\analisis\Gen{1,2,3}_analisis.json`; contenido de cada ficha ya extraído en formato de datos del generador: `analisis\Gen{1,2,3}_datos.json`. Referencia visual: `analisis\referencia_Gen1_todas.png` (hoja de contactos de las 44 páginas) y `analisis\referencia_Gen1_p06_Felyne.png`.

---

## 1. Concepto

Bestiario en español: **una página A4 = un monstruo** («ficha»). No hay portada, índice, separadores ni páginas especiales en ninguno de los tres: **todas las páginas son fichas** con la misma plantilla. Estética de pergamino envejecido con orla tribal, adornos de esquina rojos tipo greca, un dragón (emblema) en óvalo de marca de agua, tipografías caligráficas.

Cada «Gen» es un lote de monstruos (no se corresponde con generaciones oficiales del juego):
- **Gen1** (44): Rathalos, Apceros, Aptonoth, Bullfango, Cephalos, Felyne, Genprey, Hornetaur, Ioprey, Kelbi, Mosswine, Melynx, Velociprey, Vespoid, Basarios, Cephadrome, Diablos, Gendrome, Gravios, Gypceros, Iodrome, Khezu, Monoblos, Plesioth, Rathian, Velocidrome, Yian Kut-Ku, Fatalis, Lao-Shan Lung, Kirin, Rathalos Celeste, Rathalos Plateado, Diablos Negra, Gravios Negro, Yian Kut-Ku Azul, Plesioth Verde, Rathian Rosado, Rathian Dorado, Gypceros Morado, Khezu Rojo, Monoblos Blanco, Lao-Shan Lung Pálido, Fatalis Carmesí, Yian Garuga Cicatrizado.
- **Gen2** (40): Anteka, Blango, Ceanatauro, Conga, Giaprey, Gran Insecto Trueno, Hermitauro, Popo, Remobra, Shakalaka, Blangonga, Bulldrome, Congalala, Daimyo Hermitaur, Giádromo, Rey Shakalaka, Rajang, Shen Gaoren, Shogun Ceanataur, Camaleones (Chameleos), Kushala Daora, Kushala Daora oxidado, Lunastra, Teostra, Fatalis blanco, Yama Tsukami, Akantor, Tigrex, Blangonga Cobre, Congalala Esmeralda, Rajang furioso, Hipnocatrice, Laviente, Lavasioth, Nargacuga, Daimyo Hermitaur Ciruela, Ceanataur Shogun de Terra, Ukanlos, Reina vespoide, Yian Garuga.
- **Gen3** (14, en curso): p.1–5 son **copias idénticas** de Gen1 (Rathalos, Apceros, Fatalis, Lao-Shan Lung, Kirin; textos idénticos, comprobado). Nuevas: Altaroth, Bnahabra, Baggi, Delex, Epítome (Epioth), Pez, Giggi, Jaggi, Jaggia. Parece que Gen3 se empezó a partir de una copia de Gen1.

Orden dentro de cada Gen: primero monstruos pequeños (0,5–1 estrella), luego grandes, después dragones ancianos y finalmente subespecies/variantes. No es estrictamente alfabético.

---

## 2. Configuración del documento (idéntica en Gen1/2/3)

| Parámetro | Valor |
|---|---|
| Formato | A4 vertical, 210 × 297 mm (595,2756 × 841,8898 pt) |
| Páginas enfrentadas | No (`BOOK="0"`): páginas sueltas |
| Márgenes | 40 pt = **14,11 mm** en los 4 lados (no se respetan: la ficha ocupa 20–190 mm en horizontal) |
| Sangrado | **0** en los 4 lados (el pergamino deja blanco alrededor: 20 mm a los lados, 19,5 mm arriba, ~18,3 mm abajo) |
| Primera página | 1 (`FIRSTNUM`); sin secciones |
| Unidades de la interfaz | mm (`UNITS="1"`) |
| Página maestra | Solo `Normal`, **vacía** (0 objetos), aplicada a todas. Todo el diseño está en las propias páginas |
| Capas | 1: `Fondo` (visible, imprimible) — todos los marcos en la capa 0 |
| Línea base | 14,4 pt (no se usa) |
| Fuente por defecto | Arial Regular 12 pt; idioma de documento `es` (el estilo de carácter por defecto dice `en_GB`, los textos llevan `LANGUAGE="es"`) |
| Gestión de color | **Desactivada** (`HCMS="0"`). Perfiles declarados: RGB «sRGB display profile (ICC v2.2)», CMYK/impresora «ISO Coated v2 300% (basICColor)» |
| Exportación PDF guardada | PDF **1.4** (`Version="14"`), salida **RGB** (`RGBMode="1"`), imágenes 300 ppp (`PicRes`/`Resolution` 300), compresión automática y calidad máxima, fuentes incrustadas, sin marcas de corte ni sangrado, sin perfiles. Es un perfil de **pantalla/impresión doméstica**, no de imprenta |
| Disposición en lienzo | Páginas apiladas en vertical: `PAGEXPOS=100.00063`, `PAGEYPOS = 20.00126 + i × 881.88976` pt (alto de página + hueco de 40 pt) |

### Estilos
**No hay estilos propios.** Solo existen «Default Paragraph Style» (interlineado fijo 15, alineación izquierda) y «Default Character Style» (Arial 12, negro). No hay estilos de línea, de tabla ni de celda propios. **Todo el formato es directo** (en el `DefaultStyle` de cada marco y en cada `ITEXT`). Los «estilos» de la tabla de abajo son, por tanto, convenciones reproducidas a mano; si se crean estilos reales en un documento nuevo, se pueden nombrar así.

| Estilo de facto | Fuente | Cuerpo | Alineación | Interlineado | Otros |
|---|---|---|---|---|---|
| Intro (entradilla) | Blackadder ITC Regular | 12 (11 si no cabe) | Justificado forzado (`ALIGN=4`); centrado (`1`) en poemas (Fatalis, Lao-Shan Lung) | Automático (`LINESPMode=1`) | color Black |
| Título de sección / Hábitat / Comportamiento | HP-Coronet Bold Italic | 15 | Centrado (`1`) | Automático | Subrayado: `FEATURES="inherit underline"`, `TXTULP=50` (posición 5 %), `TXTULW=4` (grosor 0,4 %) |
| Cuerpo | Coronet Regular | 12 (11 en páginas largas) | Justificado forzado (`4`) | Automático (≈ 5,72 mm por línea a 12 pt) | — |
| Ficha: encabezado («Clase Monstruo», «Elemento», «Envergadura», «Debilidades») | HP-Coronet Bold Italic | 12 | Izquierda (`0`) | Automático | Subrayado TXTULP 50 o 100, TXTULW 4 |
| Ficha: valor | Coronet Regular | 12 | Izquierda | Automático | Precedido de **3 espacios**; sin sangría si el valor es largo («Dragón Anciano», «Bestia con colmillos») |
| Número de página | Blackadder ITC Regular | 16 (DefaultStyle Coronet 17) | Izq. (trail centrado) | — | Texto literal « 102» |

**Truco del usuario con la justificación forzada:** como `ALIGN=4` estira también la última línea, el usuario **añade muchos espacios al final** de cada texto de cuerpo para que la última línea no se abra. Conservarlo al editar; si se escribe texto nuevo sin ese relleno, usar `ALIGN=3` (justificado normal) en ese marco — el generador lo hace automáticamente.

### Colores
27 colores definidos e idénticos en los 3 documentos: los de serie (Black, White, Cyan, Magenta, Yellow, Red, Green, Blue, Registration, Rich Black 60/40/40/100, Cool Black 60/0/0/100, Warm Black 0/60/29,8/100, Brown) más una paleta propia que **casi no se usa**:

| Nombre | Espacio | Valores | ¿Se usa? |
|---|---|---|---|
| **AmarilloFondo** | CMYK | 3,4 / 4,1 / 86,9 / 0 | **Sí**: relleno del polígono de la banda de rango |
| **libro viejo** | RGB | 237 / 228 / 200 | **Sí**: fondo del número de página (transparencia 0,76) |
| **Black** | CMYK | 0/0/0/100 | **Sí**: texto y contorno de la banda de rango |
| Amarillo Claro | CMYK | 0/0/53,1/0 | no |
| Gris editorial | RGB | 51/51/51 | no |
| Gris muy oscuro | RGB | 34/34/34 | no |
| Marfil claro / Marfil cálido / Marfil suave | RGB | 255/255/240 · 245/243/232 · 247/245/238 | no |
| Papel antiguo | RGB | 242/237/219 | no |
| Pergamino New / claro / clásico / envejecido / oscuro | RGB | 203/170/110 · 243/238/217 · 239/230/200 · 232/220/192 · 225/211/176 | no (ojo: «Pergamino clásico» tiene un salto de línea al final del nombre en el XML) |

El color real del diseño viene de las **imágenes** (pergamino, orla, adornos rojos), no de colores de Scribus. Las imágenes son RGB/RGBA.

### Tipografías (comprobado con `scribus.getFontNames()` y el registro de Windows)

| Fuente (nombre Scribus) | Uso | Archivo | Estado |
|---|---|---|---|
| Coronet Regular | Cuerpo y valores de la ficha | `C:\Program Files\Scribus 1.6.5\share\fonts\URWFonts-1.41\Coronet.ttf` | Disponible **solo dentro de Scribus** (fuente URW que trae Scribus; no está instalada en Windows) |
| HP-Coronet Bold Italic | Títulos de sección, encabezados de ficha | `C:\Users\jofre\AppData\Local\Microsoft\Windows\Fonts\HP-Coronet-Bold-Italic.ttf` | Instalada (usuario) |
| Blackadder ITC Regular | Intro y número de página | `C:\Windows\Fonts\ITCBLKAD.TTF` | Instalada (sistema) |
| Arial Regular | Solo el marco vacío del fondo del nº de página | `arial.ttf` | Instalada |

En el PDF de prueba exportado aparecen incrustadas: ArialMT, BlackadderITC-Regular, Coronet, HP-Coronet_Bold_Italic. No hay sustituciones. Si se mueve el proyecto a otro equipo, hay que llevar HP-Coronet y Blackadder (Coronet viaja con Scribus).
Peculiaridad: «Hábitat» se escribe «Habitat» y la tilde es un **marco aparte** de 3,7 × 5,3 mm con el carácter «´» (Coronet Regular) en x=63,35, y=216,52 (`tilde_habitat`).

---

## 3. Anatomía de la página-ficha (coordenadas en mm desde la esquina superior izquierda de la página)

Página modelo de referencia: **Gen1 p.1 (Rathalos)** — la más completa (5 estrellas, elemento, 2 envergaduras con coronas, 2 debilidades, partes rompibles, 4 iconos de hábitat). 53 marcos. Orden de la lista = **orden de apilado** (de abajo arriba) en el XML.

Leyenda de escalado de imagen: `SCALETYPE 0 + RATIO 1` = «ajustar imagen al marco, proporcional» · `SCALETYPE 0 + RATIO 0` = ajustar al marco deformando · `SCALETYPE 1` = escala libre (con desplazamiento: se usa para recortar texturas). En el .sla la escala `LOCALSCX/Y` es relativa a los **píxeles** de la imagen (tamaño mostrado en pt = px × LOCALSC), y `LOCALX/Y` va en unidades de imagen sin escalar.

### 3.1 Elementos fijos (iguales en todas las páginas; no tocar)

| Rol (nombre en scripts) | Tipo | x | y | ancho | alto | Giro | Imagen / contenido | Escalado / notas |
|---|---|---|---|---|---|---|---|---|
| `fondo_pergamino` | img | 20,00 | 19,50 | 170,00 | 259,18 | 0 | `Monster Hunter/undefined - Imgur.png` (1080×1920) | ajustado deformando; ≈160 ppp efectivos |
| `fondo_oval_dragon` | img | 36,89 | 100,11 | 136,23 | 167,50 | 0 | `Monster Hunter/Frames/Sin título-5.jpg` (500×500) | deformando; **transparencia 0,2** (opacidad 80 %); solo ~93 ppp |
| `adorno_esquina` ×12 | img | ver abajo | | 28,0 × 23,25 (y piezas de 9,15×18,4 y 10,5×54,5) | | 0/90/180 | `Frames/Sprite-0002*.png` | Grecas rojas que enmarcan el bloque central y los bloques de Hábitat y Comportamiento |
| `rango_marcapaginas` | img | 132,20 | 32,08 | 16,62 | 15,00 | 0 | `Iconos/Bookmarkt.png` | cinta roja vertical a la izquierda de la banda |
| `rango_marcapaginas_rojo` ×3 | img | 136,7–137,2 | 32,8–33,8 | 6,5–7,6 | 10,5–12,5 | 0 (rot. interna 360/270) | `Frames/1777832_7468_Red.png` | recortes de textura roja (escala libre, transparencia 0,4 y 0,7) |
| `rango_banda_fondo` | polígono | 139,70 | 32,78 | 50,60 | 8,50 | 0 | relleno **AmarilloFondo**, contorno Black 1 pt | base de la banda de rango |
| `rango_banda_textura` | img | 139,70 | 32,78 | 50,60 | 8,50 | 0 | `Frames/pngwing.com (60)InvertidoViejo.png` | contorno Black; textura envejecida |
| `tilde_habitat` | texto | 63,35 | 216,52 | 3,70 | 5,30 | 0 | «´» | tilde de «Habitat» |
| `pagnum_fondo` | texto | 101,70 | 270,50 | 7,00 | 5,00 | 0 | « » (Arial) | relleno «libro viejo», transparencia 0,76 |
| `pagnum` | texto | 101,50 | 269,30 | 7,00 | 7,00 | 0 | « 102» | **literal, no automático: «102» en las 98 páginas** |
| `habitat_titulo` | texto | 41,00 | 215,50 | 49,58 | 7,00 | 0 | «Habitat» | estilo título de sección |
| `comportamiento_titulo` | texto | 101,00 | 215,50 | 67,50 | 7,00 | 0 | «Comportamiento» | idem |

Posiciones de las 12 grecas (`adorno_esquina`, x, y, giro, archivo): (94,0; 210,5; 0; Sprite-0002) · (36,75; 99,38; 0; Sprite-0002222222222) · (37,0; 210,5; 0; Sprite-0002) · (144,0; 99,38; 0; Sprite-0002) · (96,0; 268,62; 180; Sprite-0002) · (173,25; 268,62; 180; Sprite-0002) · (173,25; 212,5; 180; Sprite-0002) · (145,8; 212,5; 180; Sprite-000222) · (42,35; 181,58; 180; Sprite-000222222, 10,5×54,51) · (44,0; 215,43; 180; Sprite-00022222, 9,15×18,4) · (148,75; 97,6; 90; Sprite-00022222, 9,15×18,4). En Gen1 p.2–11 y algunas de Gen2/3 las dos grecas de (146/173; 212,5) están en y=213,5. En objetos girados, XPOS/YPOS es el punto de giro (esquina superior izquierda antes de girar).

### 3.2 Elementos variables (contenido de cada monstruo)

| Rol | Tipo | x | y | ancho | alto | Contenido | Variación observada |
|---|---|---|---|---|---|---|---|
| `icono_monstruo` | img | 87,50 | 31,00 | 35,00 | 35,00 | Icono del monstruo (`Monster Hunter/Monstruos/...`) | proporcional y centrado. Excepciones: Gen1 p.11 Mosswine (85; 35,5; 40×30), Gen2 p.18 Shen Gaoren (87,5; 26; 35×40) |
| `titulo_imagen` | img | 66,75 | 49,58 | 76,50 | 63,00 | **Título como imagen**: `Monster Hunter/Frames/Titulo_<Nombre>.png` (cartela de pergamino con el nombre ya rotulado; 4675×4675 px, 300 ppp) | deformando (RATIO 0), escala 0,04639 × 0,03820. Constante |
| `intro` | texto | 47,50 | 106,00 | 89,00 | 22,00 | Entradilla en Blackadder | es el marco más retocado: x 43–49,5, y 98–110, ancho 85–100, alto 18–39 |
| `ficha_lateral` | texto | 150,50 | 106,00 | 22,90 | 77,00 | Ficha técnica (ver 3.3) | alto 80 en dragones ancianos de Gen2 |
| `ficha_icono` | img | ≈163–167 | según línea | 4,0 | 4,0 (3,76) | Iconos de elemento/debilidad/clase | ver 3.3 |
| `ficha_corona_min` / `_max` | img | 148,0 | según línea | 5,0 | 5,0 | `Iconos/crownSmall.png` / `crownBig.png` | solo si hay 2 envergaduras (mín./máx.) |
| `seccion_titulo` (1) | texto | 41,50 | 132,00 | 98,00 | 6,75 | «Fisiología» | y 127–136; x 44,5 en algunos |
| `seccion_texto` (1) | texto | 41,50 | 140,00 | 98,00 | 28,00 | cuerpo | y 135–143, alto 15–41 |
| `seccion_titulo` (2) | texto | 41,50 | 171,08 | 98,00 | 6,50 | «Talento» | y 166–179 |
| `seccion_texto` (2) | texto | 41,50 | 179,08 | 98,00 | 33,06 | cuerpo | alto hasta 59 (Gen2) |
| `ficha_partes_rompibles` | texto | 150,50 | 184,00 | 22,90 | 9,34 | «Partes Rompibles» (P y R en HP-Coronet, resto Coronet, subrayado) | opcional (y=187 en Gen2) |
| `img_partes_rompibles` | img | 150,00 | 192,00 | 17,00 | 16,00 | `Monster Hunter/Debilidades/MHW-<Nombre>.webp` | opcional; solo existen Diablos, Kirin, Kushala Daora, Rathalos y Teostra (reutilizado en subespecies) |
| `habitat_texto` | texto | 41,00 | 224,25 | 49,58 | 19–44 | cuerpo | |
| `habitat_icono` ×1–4 | img | 42 + 12·i (≈) | ≈250 (237–260) | 10,0 | 10,0 | `Iconos/<entorno>.png` | colocados a mano bajo el texto de hábitat; máx. 4 en una fila |
| `comportamiento_texto` | texto | 100,66 | 224,25 | 67,25 | 42,00 | cuerpo | alto 46 o 53 en páginas largas |
| `rango_banda_rojo` ×3 | img | 139,70 | 32,93 | 50,60 | 8,20 | `Frames/1777832_7468_Red.png` recortado | solo en monstruos con estrellas; escala libre 0,026424, transparencia 0,5, rot. interna 27/27/20 |
| `rango_estrella` / `rango_media_estrella` | img | 147,2 / 155,2 / 163,2 / 171,2 / 179,2 | 33,28 | 7,5 | 7,5 | `Iconos/star.png` / `starHalf.png` | se llenan **de derecha a izquierda**; la media estrella ocupa la posición siguiente a la izquierda (0,5 → media en 179,2; 2,5 → 179,2 + 171,2 + media en 163,2 (a veces 161)) |
| `rango_banda_especial` ×3 | img | 139,6–140,6 | 32,9 | 49,6–50,6 | 8,2 | 2 × `Iconos/FondoNubes.png` + `Iconos/Mundo ardiendo.png` (Fatalis y variantes) **o** `Iconos/CiudadLlamas.png` (resto de dragones ancianos/«élite») | sustituye a las 3 bandas rojas y a las estrellas (0 estrellas) |

Rango de dificultad usado: 0,5 a 5 estrellas en pasos de 0,5. Banda especial (sin estrellas) en: Fatalis, Lao-Shan Lung, Lao-Shan Lung Pálido, Fatalis Carmesí (Gen1); Shen Gaoren, Kushala Daora, Kushala Daora oxidado, Lunastra, Teostra, Fatalis blanco, Yama Tsukami (Gen2); Fatalis, Lao-Shan Lung (Gen3). Ojo: Kirin, Chameleos, Akantor, Ukanlos, Laviente y Rajang llevan 5 estrellas, no banda especial.

### 3.3 Ficha lateral (marco 150,5 / 106 / 22,9 × 77 mm)

Estructura de párrafos (n = índice de párrafo desde 0; las líneas vacías cuentan):
```
0  Clase Monstruo            (encabezado subrayado)
1     Wyvern volador         (valor con 3 espacios; + icono de clase opcional: green-tea = herbívoro, dead-fish)
2  (vacío)
3  Elemento                  (bloque OPCIONAL: solo si el monstruo tiene elemento)
4     Fuego   [icono]
5  (vacío)
6  Envergadura
7     ±1.140,6 cm  [corona pequeña a la izquierda]   (1 valor o 2 = mín./máx.)
8     ±2.248,6 cm  [corona grande]
9  (vacío)
10 Debilidades
11    Dragón  [icono]
12    Trueno  [icono]
```
- **Posición vertical de cada icono: `y = 106,8 + n × 5,72` mm** (paso de línea medido de Coronet 12 pt con interlineado automático; explica 322 de los 327 iconos de los 3 documentos con ±0,8 mm).
- Iconos de elemento/debilidad: 4 × 4 mm (a veces 4 × 3,76), x ≈ justo después de la palabra: Fuego/Agua/Hielo 163, Trueno/Dragón 164–165, Veneno 164,5; fórmula usada por el generador `x ≈ 151,5 + 1,45 × nº de caracteres (incluidos los 3 espacios)`, tope 168,5.
- Coronas: 5 × 5 mm, x = 148, a la altura de cada envergadura (min = `crownSmall`, max = `crownBig`).
- Icono de clase: `green-tea.png` en x=167, y=113 (herbívoros: Apceros, Aptonoth, Kelbi, Mosswine…); `dead-fish.png` en x=160 (Gen3, Epioth).
- Correspondencia palabra → icono (`Monster Hunter/Iconos/`): Fuego → `fire.png`, Agua → `Water.png`, Trueno → `trueno.png`, Hielo → `Ice.png`, Dragón → `dragonElement.png`, Veneno → `PoisonStatus.png`.
- Caben ~13 párrafos en los 77 mm. Si hay más, el marco desborda (en Gen2 se alargó a 80 mm).

### 3.4 Variantes de página observadas
- **Normal** (≈85 %): como Rathalos/Felyne.
- **Dragón anciano / élite**: banda especial en lugar de estrellas; a menudo intro en verso centrada a 11 pt y marcos más altos (Fatalis Gen1 p.28: intro 44,5/98/98×39 centrada a 11 pt; secciones a 11 pt; comportamiento 46 mm de alto).
- **Página larga**: cuerpos a 11 pt (Gen1 p.28–29; Gen2 p.20, 27, 35, 38, 40; Gen3 p.3–4) y/o marcos de comportamiento de 46–53 mm.
- **Gen3 p.11 «Pez»**: segunda sección «Tipos» en lugar de «Talento», y tres marcos de 34,5 mm en columna (x = 42,5 / 80,5 / 115,5; y=160,08) con listas. **Hay dos marcos de cuerpo superpuestos en la misma posición (41,5; 181,08) con textos distintos** — probablemente un resto de edición; conviene preguntar al usuario.
- Iconos provisionales: Fatalis Carmesí (Gen1 p.43), Fatalis blanco (Gen2 p.25) y Laviente (Gen2 p.33) usan `Monstruos/MH4U-Icono_Interrogante.webp`. Existen alternativas en disco: `Monstruos/Crimson_Fatalis.webp` y `Monstruos/FrontierGen-Laviente_Icon.webp` (no hay icono de Fatalis blanco).
- Erratas detectadas en textos (no corregidas): Rathalos «Sn grandes wyverns…», Felyne «Levan un pequeño pico…», Fatalis debilidad «Dragon» sin tilde.

---

## 4. Diferencias Gen1 / Gen2 / Gen3

| Aspecto | Gen1 | Gen2 | Gen3 |
|---|---|---|---|
| Configuración, maestra, capas, colores, estilos, PDF | idénticos | idénticos | idénticos |
| Plantilla de página (fijos) | 53 marcos tipo | igual | igual |
| Páginas | 44 | 40 | 14 (en curso) |
| Contenido | ver §1 | ver §1 | p.1–5 = copia literal de Gen1 p.1, 2, 28, 29, 30 |
| Ficha lateral alto 80 | — | 5 dragones ancianos | — |
| Partes rompibles | 7 textos + 9 imágenes (Rathalos, Diablos, Kirin, R. Celeste, R. Plateado, Diablos Negra, Rathian, R. Rosado, R. Dorado) | 4 (Kushala, K. oxidado, Lunastra, Teostra) en y=187/193 | 2 (copias de Gen1) |
| Particularidades | Mosswine icono 40×30 | Shen Gaoren icono 35×40; Akantor: título y texto de Comportamiento subidos 2–4 mm (texto 53 mm de alto, también Ukanlos) | Pez con columnas; marco duplicado |

Las rutas de imagen son **relativas al .sla** en los tres (`Monster Hunter/...`), y **ninguna imagen referenciada falta** en disco (comprobado: Gen1 133 archivos distintos, Gen2 125, Gen3 70; 0 rotas).

---

## 5. Cómo editar un documento existente sin romperlo

1. **Nunca** abrir/guardar los originales directamente desde un script. Trabajar sobre una copia: `Copy-Item` del .sla a la carpeta de trabajo.
2. **Rutas relativas:** si la copia se pone en otra carpeta, las imágenes dejan de encontrarse (Scribus busca `<carpeta del .sla>\Monster Hunter\...`). Soluciones: (a) poner la copia en el Escritorio con otro nombre; (b) crear en la carpeta temporal una unión de directorio: `New-Item -ItemType Junction -Path "<tmp>\Monster Hunter" -Target "C:\Users\jofre\Desktop\Monster Hunter"` (probado; no copia nada); (c) usar el generador, que reescribe los `PFILE` relativos a la carpeta de salida.
3. Los marcos **no tienen nombre** en el XML (`ANNAME` vacío); Scribus les pone al abrir nombres automáticos según el idioma de la interfaz («Imagen17», «Texto18», «Polígono25»…) que **no son estables**. Para localizar un marco usar su rol por posición (`analizar_sla.py --roles`) o `getPosition`/`getSize` en Scribus con tolerancia de ±4 mm.
4. Al cambiar un texto conservar el formato: en Scribus usar `setText` y después reaplicar fuente/cuerpo, o mejor editar a nivel XML sustituyendo los `CH` de los `ITEXT` (como hace `generar_paginas_mh.py`). Mantener los 3 espacios iniciales en la ficha y el relleno de espacios finales en los cuerpos justificados.
5. Si se alarga un texto: comprobar `textOverflows()`; el usuario resuelve reduciendo a 11 pt o alargando el marco (comportamiento hasta 46–53 mm). No bajar la ficha lateral de 12 pt (se descuadran los iconos): mejor alargar el marco o sacar el valor sin sangría.
6. Si se añade/quita un elemento o debilidad, **recolocar los iconos** con `y = 106,8 + n × 5,72`.
7. Mantener el orden de apilado (orden de los `PAGEOBJECT`): fondo y óvalo abajo, adornos y textos encima, iconos al final.
8. El número de página « 102» es texto fijo; si se quiere numeración real habría que sustituirlo por el carácter de número de página (`chr(30)` / `<var name="pgno"/>`) o escribir el número a mano. **Pendiente de decidir con el usuario.**
9. Para mover/duplicar páginas completas, preferir el generador (`--modo anexar`) o la copia de página de Scribus (no hay maestra con contenido que lo haga por nosotros).

---

## 6. Procedimiento recomendado para crear un documento nuevo (probado el 23/11/2026)

Herramientas en `C:\Users\jofre\.claude\scribus-expert\scripts\` (detalle en la cabecera de cada script):

1. **Datos**: preparar un JSON con una entrada por monstruo (formato en la cabecera de `generar_paginas_mh.py`; ejemplo en `scripts\ejemplo_datos.json`). Para localizar título, icono y partes rompibles usar `MonsterHunter_imagenes.json/.csv` (campo `titulo_png`, `icono_preferido`, `partes_rompibles`; `db` trae tipo, elementos y debilidades en inglés de `monsters.json`). Textos que falten → el generador pone «[PENDIENTE: …]» visible.
   - Para editar o reutilizar una ficha existente: `python generar_paginas_mh.py extraer --sla "<.sla>" --paginas 0,5 --salida datos.json` (incluye la `maquetacion` propia de cada página para reproducirla fielmente). Ya están extraídas todas: `analisis\Gen{1,2,3}_datos.json`.
2. **Generar** (Python normal, sin Scribus):
   `python generar_paginas_mh.py generar --plantilla "C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla" --modelo 0 --datos datos.json --salida "<ruta nueva>.sla" [--modo nuevo|anexar]`
   - `nuevo`: documento solo con las páginas generadas (misma configuración, colores, PDF…).
   - `anexar`: copia de la plantilla + páginas nuevas al final (p. ej. continuar Gen3 en un archivo nuevo).
   - Clona la página modelo completa (adornos, texturas recortadas, transparencias idénticas) y sustituye: título, icono, intro, 2 secciones, ficha + iconos alineados, coronas, estrellas o banda especial, partes rompibles, hábitat + iconos, comportamiento y nº de página.
   - Se niega a escribir sobre los originales o sobre un archivo existente (salvo `--sobrescribir`).
3. **Verificar, ajustar y exportar** dentro de Scribus (sin GUI):
   `& "C:\Program Files\Scribus 1.6.5\Scribus.exe" -g -ns -py "C:\Users\jofre\.claude\scribus-expert\scripts\verificar_sla_scribus.py" "<.sla>" --ajustar --guardar "<.sla ajustado>" --pdf "<.pdf>"`
   - Detecta desbordamientos y los corrige bajando el cuerpo 12 → 11 → 10,5 → 10 (no toca la ficha lateral); detecta imágenes no encontradas; detecta el solape texto de hábitat/iconos y baja los iconos si hay sitio. Log en `<.sla>.verificacion.log`.
4. **Revisión visual**: renderizar el PDF a PNG (PyMuPDF; el Python del sistema no lo tiene — se instaló en un venv temporal) y revisar página a página. Revisar sobre todo la intro (su caja varía mucho entre páginas) y la posición de los iconos de hábitat.
5. Entregar .sla + PDF + JSON de datos; listar marcadores pendientes.

Prueba realizada: regeneración de Rathalos, Apceros y Fatalis desde sus datos extraídos + Zinogre nuevo con marcadores → 4 páginas, 0 desbordamientos tras el ajuste, aspecto prácticamente idéntico al original (comparado visualmente en ficha lateral y bloque de hábitat). Modo `anexar` sobre Gen3 → 15 páginas, correcto.

### Ajuste automatico de la maquetacion (25/11/2026, usado para ClaudeGen3.sla)
Tras `generar`, ejecutar dentro de Scribus `scripts\ajustar_maquetacion_mh.py "<.sla>" --guardar "<.sla>" [--pdf preview.pdf --dpi 110]` (~4-5 min para 57 paginas; log `<.sla>.ajuste.log`). Sustituye a `verificar_sla_scribus.py --ajustar` para paginas nuevas: apila intro / titulo 1 / texto 1 / titulo 2 / texto 2 segun la altura REAL del texto (busqueda binaria del alto minimo sin desbordar), limite y=209 mm (a 210,5 la ultima linea pisa la greca inferior derecha), reparte el espacio sobrante en los huecos, baja a 11/10,5/10 pt solo si no cabe; habitat con iconos centrados (centro x=65,8, paso 12) en el hueco libre (y max 258); comportamiento hasta y=269; ficha lateral alargada a 80-81 mm si desborda (14 parrafos); avisa si un valor de la ficha parte linea.
Lecciones:
- **Marco de titulo de seccion: 7,5 mm de alto**, no 6,5: con 6,5 «Tipos» (p con descendente) desborda y solo se ve «Ti».
- En la ficha lateral (22,9 mm a 12 pt) **no caben** «[PENDIENTE]» (usar «[Pendiente]») ni «Wyvern de colmillos» (partir en 2 parrafos «   Wyvern de» / «    colmillos», como Bullfango en Gen1; el generador lo hace si la clase trae `\n`). «Bestia con colmillos» y «Dragón anciano» (sin sangria) si caben.
- Intro en verso con primera linea larga: x 46, y 101, w 92, centrada, 11 pt (a y=98 pisa las grecas superiores).

### Alternativa: construir desde cero con la API
Posible (todas las medidas están arriba), pero no recomendable: las bandas de rango usan recortes de textura con desplazamientos y giros internos (`LOCALX/Y`, `LOCALROT`) y transparencias que son tediosos de replicar con `createImage`/`setImageOffset`/`setImageScale`. Clonar la página modelo es exacto.

---

## 7. Scribus en este equipo (verificado)

- Ejecutable: `C:\Program Files\Scribus 1.6.5\Scribus.exe` (no hay `scribus.exe` en minúsculas; Windows no distingue).
- **Modo sin GUI funciona**: `Scribus.exe -g -ns -py "script.py" arg1 arg2 ...` — abre, ejecuta y **se cierra solo** al terminar el script (código 0). Tarda ~20–60 s según el documento.
- **Los argumentos del script van directamente tras la ruta del .py, SIN `--`**: con `--` el script **no se ejecuta** (probado). Los argumentos que empiezan por `--` sí llegan a `sys.argv`.
- El directorio de trabajo del script es `C:\Users\jofre`; usar rutas absolutas y escribir log a archivo (no hay consola).
- API confirmada en 1.6.5: `openDoc, saveDocAs, closeDoc, pageCount, gotoPage, getPageItems, getPosition, getSize, textOverflows, getFont, getFontSize, setFontSize, layoutText, getTextLines, getAllText, getImageFile, moveObjectAbs, PDFfile, duplicateObjects, copyObjects, pasteObjects, createTable…` (lista completa: ver `dir(scribus)`).
- `PDFfile()` toma la configuración PDF guardada en el documento; atributos disponibles: `file, pages, resolution, version, outdst, useDocBleeds, bleedt/b/l/r, cropMarks, bleedMarks, registrationMarks, colorMarks, fontEmbedding, compress, quality, downsample, …`.
- Rendimiento/tamaño: el PDF de Gen1 pesa 67 MB porque los títulos son PNG de 4675 × 4675 px (≈1550 ppp efectivos) y la textura roja de 5000 × 5000. Para un PDF digital ligero bajar `pdf.resolution`/`downsample` (p. ej. 150–200 ppp).
- Las fuentes Coronet/HP-Coronet/Blackadder están disponibles para Scribus (`getFontNames()` las devuelve) y se incrustan.
