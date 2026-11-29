# Formato de intercambio: mh-content-creator → scribus-expert

Versión 1 (24/11/2026). Describe lo que entregará mh-content-creator por cada monstruo nuevo (Gen3 en adelante) para que scribus-expert lo maquete con `C:\Users\jofre\.claude\scribus-expert\scripts\generar_paginas_mh.py`.

## 1. Carpetas y archivos

```
C:\Users\jofre\Documents\MH_Fichas\
  FORMATO_INTERCAMBIO.md          (este documento)
  Gen3\
    Lagiacrus.json                (datos para el generador)
    Lagiacrus.md                  (informe legible: fuentes y avisos)
    ...
  Gen4\ ...
```

- Una carpeta por generación: `C:\Users\jofre\Documents\MH_Fichas\GenN\`.
- Nombre de archivo: nombre del monstruo sin tildes y con `_` en lugar de espacios (`Gran_Jaggi.json`, `Lagiacrus_Abisal.json`).
- Codificación UTF-8 sin BOM, sangría de 1 espacio (igual que `ejemplo_datos.json`), `ensure_ascii=False` (tildes reales, no `\u00e1`).

## 2. El archivo JSON (uno por monstruo)

- Es una **lista con un único objeto** (`[ { ... } ]`), porque el generador espera una lista. Para generar varias páginas a la vez, scribus-expert concatena las listas en el orden de la generación (pequeños → grandes → dragones ancianos → subespecies).
- Los campos son **exactamente los de la entrada «Zinogre» de `scripts\ejemplo_datos.json`** (la que representa un monstruo nuevo), en el mismo orden:

| Campo | Tipo | Contenido |
|---|---|---|
| `nombre` | texto | Nombre que se muestra/usa el usuario (ES si existe) |
| `titulo_png` | texto | `Monster Hunter/Frames/Titulo_<Nombre>.png`, relativo al Escritorio. Si no existe → `Monster Hunter/Frames/Titulo_Agnaktor.png` (se avisa en el .md) |
| `icono` | texto | Ruta relativa al Escritorio dentro de `Monster Hunter/Monstruos/` (búsqueda recursiva) |
| `estrellas` | número | 0,5 a 5 en pasos de 0,5; `0.0` si lleva banda |
| `banda_especial` | null o texto | `null`, `"ciudad_llamas"` o `"mundo_ardiendo"` |
| `intro` | texto | Entradilla (descripción oficial del juego traducida) |
| `secciones` | lista de 2 | `[{"titulo": "Fisiología", "texto": ...}, {"titulo": "Talento", "texto": ...}]` |
| `ficha` | objeto | `clase`, `clase_icono` (`null`, `"green-tea"`, `"dead-fish"`), `elementos` (lista), `envergadura` (lista de 1 o 2 cadenas `"±1.234,5 cm"`), `debilidades` (lista) |
| `partes_rompibles` | null o texto | Solo si existe `Monster Hunter/Debilidades/MHW-<Nombre>.webp` |
| `habitat` | objeto | `texto` y `iconos` (1–4 nombres de `Monster Hunter/Iconos/` sin extensión) |
| `comportamiento` | texto | Texto del bloque Comportamiento |

- **No** se incluyen los campos que añade `extraer` a las páginas existentes (`_origen`, `ficha._texto`, `pagina`, `maquetacion`, `_otros`) ni `cuerpo_pt`: el generador usa la geometría de la página modelo, pone « 102» y ajusta el cuerpo con `verificar_sla_scribus.py`.
- Textos **sin el relleno de espacios finales** (el generador pone justificación normal, `ALIGN=3`). Saltos de línea solo con `\n` y solo si son intencionados (p. ej. un poema en la intro).
- Si falta un dato, el campo va a `null` (o lista vacía): el generador muestra «[PENDIENTE: …]» y el .md lo explica.
- (25/11/2026) La ficha lateral solo admite ~20 caracteres por línea a 12 pt: si una `clase` no cabe (p. ej. «Wyvern de colmillos»), puede ir partida con `\n` («Wyvern de\ncolmillos») y el generador hace dos párrafos. Envergadura vacía → el generador pone «[Pendiente]».
- Nombres de elemento/debilidad admitidos (tienen icono): `Fuego`, `Agua`, `Trueno`, `Hielo`, `Dragón`, `Veneno`; además `Ninguna` en debilidades.
- Longitudes objetivo (sin relleno): intro 170–300 car.; Fisiología y Talento 250–470; Hábitat 90–210; Comportamiento 220–420.

## 3. El informe .md (uno por monstruo)

```
# <Nombre> (<nombre EN>) — GenN

## Fuentes consultadas
- <URL> — qué apartado/dato salió de ella (EN / ES / Fextralife / Kiranico)

## Origen de cada apartado
- Intro: … | Fisiología: … | Talento: … | Hábitat: … | Comportamiento: … | Ficha: …

## Avisos
- Datos no encontrados: …
- Contradicciones entre fuentes o entre juegos: …
- Título: encontrado / NO encontrado (se usa Titulo_Agnaktor.png)
- Icono: ruta elegida y procedencia / NO encontrado
- Estrellas propuestas: X (A CONFIRMAR) — motivo y comparación con fichas ya maquetadas
- Clase o icono de hábitat nuevo propuesto: …
```

## 4. Ejemplo real (no inventado)

Reconstruido a partir de la ficha existente **Kirin, `MonsterHunterScribus Gen1.sla` p.30** (`analisis\Gen1_datos.json`): textos literales del usuario, sin el relleno de espacios finales ni los campos de maquetación.

```json
[
 {
  "nombre": "Kirin",
  "titulo_png": "Monster Hunter/Frames/Titulo_Kirin.png",
  "icono": "Monster Hunter/Monstruos/mhw-kirin_icon.png",
  "estrellas": 5.0,
  "banda_especial": null,
  "intro": "Dragones ancianos tan difíciles de encontrar que poco se conoce de su ecología, aunque todo el mundo sabe el gran valor de las partes del Kirin. Se dicen que son uno con el rayo, y que sus cuerpos se visten de electricidad pura al provocarlos.",
  "secciones": [
   {
    "titulo": "Fisiología",
    "texto": "Es parecido a un unicornio, tiene apariencia de caballo y un gran cuerno en espiral en la cabeza que resplandece levemente, también posee una melena. Su piel es escamosa, de color azul claro con rayas oscuras, y posee un denso pelaje que parece siempre erizado por la electricidad, especialmente en la cola, el pecho y la crin. Sus patas terminan en tres garras en forma de pezuña."
   },
   {
    "titulo": "Talento",
    "texto": "Es un monstruo particularmente pequeño, y sus movimientos rápidos y ligeros recuerdan a los de un Kelbi. Sin embargo, es un monstruo muy agresivo y con un enorme poder. Su habilidad principal consiste en invocar rayos para atacar en combate, pudiendo lanzar una lluvia de rayos a su alrededor o en frente suyo. También puede dar coces con sus fuertes patas traseras o cargar con su cuerno."
   }
  ],
  "ficha": {
   "clase": "Dragón anciano",
   "clase_icono": null,
   "elementos": [
    "Trueno"
   ],
   "envergadura": [
    "±371,4 cm",
    "±989,64 cm"
   ],
   "debilidades": [
    "Fuego"
   ]
  },
  "partes_rompibles": "Monster Hunter/Debilidades/MHW-Kirin.webp",
  "habitat": {
   "texto": "Es una criatura huidiza sin hábitat fijo, por lo que puede encontrarse en gran variedad de lugares, desde el ardiente volcán hasta las gélidas montañas nevadas.",
   "iconos": [
    "volcano",
    "mountains",
    "tower"
   ]
  },
  "comportamiento": "Parece ser relativamente pacífico y pasivo, pero es bastante capaz de lanzar una poderosa descarga de ataques relámpago contra sus enemigos."
 }
]
```

Comprobación de campos frente a `scripts\ejemplo_datos.json` (entrada «Zinogre»), hecha el 24/11/2026:
- Nivel superior (11 claves): `nombre, titulo_png, icono, estrellas, banda_especial, intro, secciones, ficha, partes_rompibles, habitat, comportamiento` → idénticas y en el mismo orden que Zinogre.
- `secciones[i]`: `titulo, texto` → idénticos.
- `ficha`: `clase, clase_icono, elementos, envergadura, debilidades` → idénticos.
- `habitat`: `texto, iconos` → idénticos.
- Diferencias con las entradas extraídas (Rathalos, Apceros, Fatalis del mismo archivo): faltan a propósito `_origen`, `ficha._texto`, `pagina`, `maquetacion` y `_otros`, que el generador trata como opcionales.

Nota: la errata del original («Se dicen que…») se conserva porque el ejemplo es literal; en las fichas nuevas el texto irá corregido.
