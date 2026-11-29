# Guía de recursos gráficos: `C:\Users\jofre\Desktop\Monster Hunter`

Analizado el 23/11/2026 (solo lectura). ≈1630 archivos. Índice reutilizable monstruo → archivos:
`C:\Users\jofre\.claude\scribus-expert\MonsterHunter_imagenes.json` (completo) y `MonsterHunter_imagenes.csv` (UTF-8 con BOM, separador `;`, para Excel). Se regenera con:
`python C:\Users\jofre\.claude\scribus-expert\scripts\indexar_imagenes.py` (Pillow opcional para anotar píxeles; el Python del sistema no lo tiene).

## Cómo se referencian desde los .sla

- **Rutas relativas a la carpeta del .sla** (el Escritorio): `PFILE="Monster Hunter/Monstruos/mhw-rathalos_icon.png"`. Barras `/`. Ninguna ruta absoluta en Gen1/2/3.
- Consecuencia: si un .sla se guarda en otra carpeta, Scribus no encuentra las imágenes (se exporta un PDF sin ellas, comprobado: 81 KB en vez de 8,6 MB). Ver soluciones en `MonsterHunter_plantilla.md` §5 (junction, guardar en el Escritorio o reescribir PFILE con el generador).
- Imágenes no incrustadas (`EMBEDDED="0"`), vista previa a resolución baja (`ImageRes="2"`).
- **Referencias rotas: 0** en los tres documentos (comprobado con `analizar_sla.py --resumen`).

## Estructura

| Carpeta | Archivos | Contenido | Usado en la plantilla como |
|---|---|---|---|
| (raíz) | 33 imágenes + PSD/zip/sla/pdf antiguos | Pergamino `undefined - Imgur.png` (1080×1920), fondos, logos, pruebas (ChatGPT Image…, pngegg…), `MHWilds-Icono_Yian_Kut-Ku.psd`, `MHWilds_Custom_Font_by_AthemWulf.zip` (fuente, no instalada ni usada), .sla/.pdf de versiones anteriores (22/01 y 25/01/2026) | `fondo_pergamino` |
| `Frames\` | 404 (387 png, 11 jpg, 4 psd, 2 zip) | **336 títulos `Titulo_<Nombre>.png`** + plantilla `Titulo_.psd` (y `Tituli_.psd`) para crear títulos nuevos; grecas `Sprite-0002*.png`; texturas `1777832_7468_Red.png` (5000×5000), `pngwing.com (60)InvertidoViejo.png`; óvalo del dragón `Sin título-5.jpg` (500×500); marcos y ornamentos de stock (pngegg, vecteezy, kindpng, toppng…) | `titulo_imagen`, `adorno_esquina`, bandas de rango, `fondo_oval_dragon` |
| `Iconos\` | 55 png | Iconos de interfaz (ver abajo) | ficha lateral, hábitat, estrellas, coronas, bandas especiales |
| `Monstruos\` (raíz) | 94 imágenes (`.webp` y `.png`) | **Iconos de monstruo seleccionados por el usuario** (los que usa en las fichas) | `icono_monstruo` |
| `Monstruos\monster-hunter-DB-master\` | 854 iconos en `icons\` + `monsters.json`, `endemicLife.json`, `quests.json`, README, LICENSE | Repositorio «Monster Hunter DB» (iconos de casi todos los juegos + datos en inglés: tipo, elementos, estados, debilidades, juegos) | iconos de Jaggi/Jaggia (Gen3) |
| `Monstruos\PNG - MHWilds-Monster-Icons-by_AthemWulf\` | 5 estilos × 29 + EXTRAS (18) | Iconos fan-art estilo MH Wilds de AthemWulf: `FLAT PNG`, `FRENZY`, `PAPER SQUARE`, `PNG (texture + shadow)`, `TEMPERED` (400×400); EXTRAS = coronas y marcos | `FLAT PNG` usado en Blangonga, Congalala, Gravios, Gypceros, Yian Kut-Ku |
| `Debilidades\` | 5 webp | Diagramas de partes rompibles: `MHW-Diablos`, `MHW-Kirin`, `MHW-Kushala_Daora`, `MHW-Rathalos`, `MHW-Teostra` (≈512×480) | `img_partes_rompibles` (también se reutilizan en subespecies: Rathalos→Rathian, R. Celeste…; Kushala→Lunastra…) |

### `Iconos\` (55)
- **Elementos/estados (ficha)**: `fire.png` (Fuego), `Water.png` (Agua), `trueno.png` (Trueno), `Ice.png` (Hielo), `dragonElement.png` (Dragón), `PoisonStatus.png` (Veneno); también `poison.png`, `meat.png`, `fireFondo.png`, `truenoFondo.png`, `meatFondo.png`, `green-teaFondo.png`, `dead-fishFondo.png` (variantes no usadas).
- **Clase**: `green-tea.png` (herbívoro), `dead-fish.png`.
- **Envergadura**: `crownSmall.png` (mínima), `crownBig.png` (máxima).
- **Rango**: `star.png`, `starHalf.png`, `Bookmarkt.png`; bandas especiales `FondoNubes.png`, `Mundo ardiendo.png`, `CiudadLlamas.png`, `TribalFlames.png` (no usada).
- **Hábitat (redondos 512×512)**: `beach`, `canyon`, `canyon1`, `canyon2`, `canyon22`, `castle`, `cave`, `coral`, `creature`, `desert`, `desertRound`, `desertRoundFondo`, `eyes`, `forest`, `lake`, `lakeRound`, `land`, `mountain`, `mountains`, `rain`, `SnowMountain`, `SnowMountainRedondo`, `thicket`, `tower`, `travel`, `travelRedondo`, `volcanic`, `volcanicFondo`, `volcano`, `volcano2`, `wave`. Más usados: `lakeRound` (46), `mountains` (23), `rain` (28), `volcano` (21), `volcanic` (16), `SnowMountainRedondo` (13), `desertRound` (13), `canyon22` (12), `thicket` (11).

## Convención de nombres → monstruo

| Fuente | Patrón | Ejemplo | Nombre extraído |
|---|---|---|---|
| Título | `Frames\Titulo_<Nombre ES>.png` — nombre en **español**, a veces junto (CamelCase) y a veces con espacios/tildes | `Titulo_RathalosCeleste.png`, `Titulo_Kushala Daora oxidado.png`, `Titulo_Giádromo.png`, `Titulo_shakalaka.png` | Rathalos Celeste (= Azure Rathalos) |
| Icono curado MHW/MHWI | `mhw[i]-<nombre_en>_icon[2].png` | `mhw-azure_rathalos_icon.png`, `mhw-lunastra_icon2.png` | azure rathalos |
| Icono curado otros juegos | `<JUEGO>-Icono_<Nombre>.webp` | `MH4U-Icono_Khezu_Rojo.webp`, `MHFU-Icono_Gran_Bicho_electrico.webp` | Khezu Rojo (mezcla ES/EN) |
| Variante | `<JUEGO>-<Nombre>_Icono.webp` / `<JUEGO>-<Nombre>_Icon.png` | `MHFG-Lao-Shan_Lung_Gris_Icono.webp`, `FUIOS-Copper_Blangonga_Icon.png` | |
| Monster Hunter DB | `icons\<JUEGO>-<Name_EN>_Icon.png` (JUEGO: MHST2, MHW, MHRise, MH4U, MHFU, MH3U, MHWI, MHWilds, MHGen, MHRS, MHST, MHGU) | `MHWI-Zinogre_Icon.png` | Zinogre |
| Wilds AthemWulf | `<estilo>\<Nombre-Con-Guiones>.png` | `FLAT PNG\Yian-Kut-Ku.png` | Yian Kut-Ku |
| Partes rompibles | `Debilidades\MHW-<Nombre_EN>.webp` | `MHW-Kushala_Daora.webp` | Kushala Daora |

El indexador normaliza (minúsculas, sin tildes ni signos: `yiankutku`) y traduce adjetivos de variante del español («Celeste→Azure», «Plateado→Silver», «Negro/a→Black», «Rojo→Red», «Oxidado→Rusted», «Gran→Great», «Reina X→X Queen», «Elevado→Risen», «Ápex→Apex»…) y algunos nombres propios (Camaleones→Chameleos, Ceanatauro→Ceanataur, Giádromo→Giadrome, Epítome→Epioth, Pez→Fish…). Además, toma como verdad las parejas título↔icono que el usuario ya usa en Gen1/2/3.

Resultado: 550 entradas; 334 con título, 504 con icono; **46 títulos sin icono asociado automáticamente** (nombres-epíteto en español: «Rathalos Rey Aterrador», «Zinogre Señor del Trueno», «Tigrex Garra Sombría», «Narwa la Creadora»…) y 7 con icono **aproximado** de la especie base (`metodo_icono = APROXIMADO_especie_base(...)`: Leshen Ancestral, Valstrax Carmesí elevado, Brachydios furioso, Gammoth glacial, Bazelgeuse Magma, Malfestio Nébula, Duramboros oxidado). Para esos, elegir el icono a mano (campo `iconos` del JSON lista todas las alternativas).

### Campos del índice (`MonsterHunter_imagenes.json` → `monstruos[]`)
`clave`, `nombres` (todas las variantes de nombre vistas), `titulo_png`, `icono_preferido` (+ `icono_preferido_px`, `metodo_icono`: `usado_en_sla` | `nombre` | `APROXIMADO_…`), `iconos` (todas las alternativas con `juego`, `fuente`: curado / wilds_athemwulf / monster-hunter-DB, y `px`), `partes_rompibles`, `db` (de `monsters.json`: `name` EN, `type`, `isLarge`, `elements`, `ailments`, `weakness`, `games`), `usado_en` (p. ej. `Gen1 p.1, Gen3 p.1`). Rutas relativas al Escritorio (`meta.base_dir`), listas para `PFILE`.

Orden de preferencia de icono: el que ya usa el usuario > carpeta raíz `Monstruos` (curados) > Wilds `FLAT PNG` > resto, a igualdad el de más píxeles.

Ejemplos:
- `rathalos` → título `Monster Hunter/Frames/Titulo_Rathalos.png`, icono `Monster Hunter/Monstruos/mhw-rathalos_icon.png` (475×477), partes rompibles `Monster Hunter/Debilidades/MHW-Rathalos.webp`, db: Flying Wyvern, Fire, débil a Dragon/Thunder, usado en Gen1 p.1 y Gen3 p.1.
- `azurerathalos` → `Titulo_RathalosCeleste.png` + `mhw-azure_rathalos_icon.png` (Gen1 p.31).
- `zinogre` → `Titulo_Zinogre.png` + `monster-hunter-DB-master/icons/MHWI-Zinogre_Icon.png` (487×475); db: Fanged Wyvern, Thunder, débil a Ice. (Aún no usado.)

## Resolución y modo de color

Todas las imágenes son **RGB/RGBA** (algunas `P`/`LA`); ninguna CMYK. Sin gestión de color en el documento.

| Recurso | Píxeles | Tamaño colocado | ppp efectivos | Valoración |
|---|---|---|---|---|
| Pergamino `undefined - Imgur.png` | 1080×1920 | 170×259 mm | ≈160 | aceptable para impresión doméstica |
| Óvalo `Sin título-5.jpg` | 500×500 | 136×167 mm | ≈93 | bajo (queda disimulado por la transparencia) |
| Títulos `Titulo_*.png` | 4675×4675 | 76,5×63 mm | ≈1550 | **sobredimensionado**: principal causa del PDF de 67 MB |
| Textura roja `1777832_7468_Red.png` | 5000×5000 | recortes | muy alta | idem |
| Iconos de hábitat/elementos | 512×512 | 10 / 4 mm | 1300 / 3250 | sobrado |
| Iconos curados `mhw-*/mhwi-*` | ≈475–690 | 35 mm | ≈350 | bien |
| Iconos curados `MHFU-*` | ≈316 | 35 mm | ≈230 | bien |
| Iconos curados `MH4U-*`, `MH3U-*`, `MHGen-*`, `MHX-*` | 100–203 | 35 mm | **≈73–150 (mediana 109)** | bajo para imprenta (300 ppp); válido en pantalla |
| Wilds AthemWulf | 400×400 | 35 mm | ≈290 | bien |
| Monster Hunter DB por juego (mediana) | MHWI 482, MHWilds 512, MHRise/MHRS 256, MHFU 128, MHST2 100, MHW 64 (!), MH4U/MHGen/MHGU 62, MH3U 54 | 35 mm | 350 / 372 / 186 / 93 / 73 / 46 / 45 / 39 | preferir MHWI/MHWilds/MHRise; evitar MHW/MH4U/MH3U/MHGen del DB |
| Jaggi/Jaggia (Gen3) `MHST2-*_Icon.png` | 100×100 | 35 mm | ≈73 | **baja** |
| Partes rompibles `Debilidades\*.webp` | ≈512×480 | 17×16 mm | ≈760 | bien |

## Huecos detectados
- Partes rompibles: solo 5 diagramas (Diablos, Kirin, Kushala Daora, Rathalos, Teostra).
- Iconos provisionales «interrogante» en Fatalis Carmesí (Gen1), Fatalis blanco y Laviente (Gen2); existen `Monstruos\Crimson_Fatalis.webp` (512 px) y `Monstruos\FrontierGen-Laviente_Icon.webp` (solo 64 px) sin usar.
- Títulos inexistentes para monstruos nuevos: crearlos desde `Frames\Titulo_.psd` (requiere Photoshop/GIMP; no automatizado). Monstruos sin título se pueden detectar en el índice (`titulo_png` vacío).
- Fuente `MHWilds_Custom_Font_by_AthemWulf.zip` en la raíz: no instalada ni usada.
