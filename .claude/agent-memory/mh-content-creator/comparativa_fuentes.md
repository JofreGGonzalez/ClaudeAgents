---
name: comparativa-fuentes
description: Comparación (24/11/2026) de 17 fichas Gen1/Gen2 del usuario con la wiki EN/ES de Fandom, Fextralife y Kiranico; qué fuente usa en cada apartado, y qué webs bloquean el acceso automático.
metadata:
  type: reference
---

# Comparativa de fuentes: fichas del usuario frente a las wikis (24/11/2026)

Complementa a [[guia-estilo-scribus]].

## Acceso a fuentes (importante para futuras investigaciones)
- **monsterhunter.fandom.com (EN y ES) devuelve HTTP 402 a WebFetch** (también con `?action=raw` y `api.php`). Los espejos (breezewiki, web.archive.org) los **deniega el clasificador de permisos**: no volver a intentarlos. Única vía: **fragmentos de WebSearch** (con `allowed_domains: ["monsterhunter.fandom.com"]` y frases clave del texto, en EN o ES). Dan citas parciales, no la página completa → la verificación es parcial. Si el usuario quiere fichas basadas en Fandom, pedirle que permita el acceso o que pegue el texto.
- **Fextralife** (monsterhunterworld.wiki.fextralife.com, monsterhunterrise.wiki.fextralife.com): **carga bien**. Da descripción del juego (EN), tamaño mín.–máx., debilidades con estrellas, partes rompibles e URL del icono. Solo cubre los monstruos de World/Rise.
- **Kiranico ES** (mhworld.kiranico.com/es/monsters): carga bien; descripción oficial **en español** de MHW y tablas de daño; tamaños a veces vacíos (Apceros = 0).
- **monsterhunterwiki.org** (wiki comunitaria nueva): carga bien, pero su texto es **distinto** del de Fandom (no es la fuente del usuario); útil como contraste.

## Hallazgos por monstruo
Leyenda: [V] verificado con un texto de la wiki (fragmento de búsqueda o página abierta); [D] deducido solo del análisis local.

1. **Rathalos (Gen1 p.1)** — Fisiología = traducción de la wiki EN («large, bipedal wyverns with a spiny, armored hide… flame sac… deadly flaming projectiles») [V]. Comportamiento = EN traducida y recortada («stalk prey from the air before swooping in… carry it away to eat in private», se omite «safe from scavengers…») [V]. Intro = descripción oficial del juego («Terrible wyverns called "Kings of the Skies"… stake wide territories centered around their nests») [V]. Hábitat = paráfrasis de «spotted in many kinds of environments, from the temperate Forest and Hills to the extreme heat of the Volcano… master of flight… far and wide» [V]. La wiki ES tiene dieta (Aptonoth, Apceros) y rivales: **descartado** [V]. Envergadura ±1.140,6/±2.248,6 cm: **no encontrada** en ninguna fuente consultada (MHW Kiranico: 1533,8–2096,19) [V negativo]. Icono `mhw-rathalos_icon.png` = Fextralife (`Mhw-rathalos_icon.png`) [V].
2. **Apceros (Gen1 p.2)** — Intro con «Acérquese con precaución» (usted): descripción oficial antigua; **no coincide** con la de MHW en Kiranico ES («Un herbívoro que ha desarrollado un grueso caparazón…») [V negativo]. Origen exacto no localizado.
3. **Felyne (Gen1 p.6)** — Intro = descripción oficial EN traducida («usually docile, they will attack viciously if provoked. Naturally curious, some try to enter human society, and are often hired by the Guild to cook…») [V]. Talento (oficios de Chef/Camarada, tienda, granjas) coincide con la wiki EN/Capcom [V parcial]. Pico/bellota no verificados.
4. **Khezu (Gen1 p.22)** — Fisiología = **wiki ES casi literal** («El Khezu es un wyvern sin coraza ni escamas, con una piel pálida y translúcida que muestra las venas… cabeza pequeña y carente de ojos, con unas fauces circulares llenas de dientes») [V]. Comportamiento: «se reproduce de manera asexual» — la wiki EN dice **hermafrodita** (autofecundación): matiz/contradicción a vigilar [V].
5. **Gravios (Gen1 p.19)** — Fisiología y Talento = **wiki ES casi literal** («forma adulta del Basarios… protuberancias tubulares que son en realidad poros», «su habilidad más característica es la de disparar un poderoso rayo térmico… gas somnífero que obtiene de su dieta») [V].
6. **Diablos (Gen1 p.17)** — Hábitat = **EN traducida literal** («commonly found in dry, arid desert environments. The soft, loose earth allows for digging and the water-rich cacti provide them with both nutrition and hydration») [V]. Comportamiento (herbívoro de cactus, rara vez vuela) concuerda con EN [V]. Partes rompibles: imagen MHW; Fextralife World cita cabeza, alas y pecho [V]. Icono Fextralife [D].
7. **Diablos Negra (Gen1 p.33)** — Envergadura mínima ±1.865,66 cm = mínimo de **Fextralife Rise** para Diablos (1865.66) [V]: el usuario toma tamaños de Fextralife cuando le conviene.
8. **Kirin (Gen1 p.30)** — Fisiología = **wiki ES literal** («Tiene apariencia de caballo y un gran cuerno espiral en la cabeza que resplandece levemente… posee un denso pelaje que parece siempre erizado por la electricidad… tres garras en forma de pezuña») [V].
9. **Fatalis (Gen1 p.28)** — Fisiología = **wiki ES literal** («Fatalis posee la apariencia de un dragón europeo típico… Posee una cola larga y se desplaza tanto reptando como a dos patas. Sus ojos son amarillos y tiene una larga lengua roja») [V]. Intro = poema de la leyenda [D]. Banda «mundo_ardiendo».
10. **Rathalos Celeste (Gen1 p.31)** — Fisiología = wiki ES, **cambiando la frase inicial** «Es similar al Rathalos» por la fórmula propia «Es una subespecie de Rathalos, por lo tanto, comparte casi todas sus características» [V]. Talento («presión de aire de sus alas») no localizado [V negativo]. Se descarta el dato EN de la «mutación genética» [V].
11. **Teostra (Gen2 p.24)** — Fisiología = EN traducida («large dragon with leonine features and fiery red coloration… grand mane… male counterpart to Lunastra») [V]. Comportamiento = EN («attacks intruders until they are dead», coopera con Lunastra, «Bond» → «Vínculo») [V]. Descarta la especulación de la ecología sobre la melena [V]. Banda «ciudad_llamas»; partes rompibles MHW-Teostra.
12. **Tigrex (Gen2 p.28)** — Fisiología = EN traducida (cuadrúpedo, cabeza y mandíbulas grandes, rayas amarillas y azules, orejas como cuernos, cola segmentada con punta espinosa) [V]. Comportamiento = EN (rugido para intimidar, sangre a extremidades/cara/ojos → brillo rojizo) [V].
13. **Laviente (Gen2 p.33)** — Fisiología = EN traducida (naranja-marrón y verde, vientre liso y blanco, crestas palmeadas en la espalda, «alas» en el cuello, espinas) [V]. Hábitat/Comportamiento = EN (isla aislada, hibernación bajo tierra/agua) [V]. Clase «Dragón serpiente» y 5 estrellas son decisión del usuario [D]. Icono «Interrogante» (se deja así).
14. **Kushala Daora (Gen2 p.21)** — Fisiología = EN traducida («dragon with metallic skin. Its large wings connect at the base of its tail… two backward curving horns… slightly reddish nose, possibly a sign of rusting») [V]. Comportamiento «pasivo por naturaleza y solo ataca cuando se le provoca» = EN [V]; «migratorio según corrientes de aire» no localizado [V negativo]. En la ficha pone Elemento «Dragón» (no viento/hielo) [D].
15. **Nargacuga (Gen2 p.35)** — Comportamiento (precavido, caza Kelbi, descansa en árboles) concuerda con la wiki ES (presa favorita Kelbi, evita trampas) [V parcial]; frases exactas no localizadas.
16. **Daimyo Hermitaur (Gen2 p.14)** — Fisiología concuerda en parte con EN (caparazón rojo y blanco, cráneo de Monoblos, pinzas en escudo, antenas largas) [V parcial]; «seis patas» y «pedúnculos oculares» no localizados (probablemente wiki ES) [D].
17. **Rajang (Gen2 p.17)** — Intro = descripción oficial (raramente visto, pocos sobreviven, pelaje dorado al enfurecerse) [V parcial; la redacción Rise «rarely sighted and seldom survived» es parecida, no idéntica].

## Conclusiones EN vs ES
- Reparto aproximado en la muestra: Fisiología → ES literal en 5 (Khezu, Gravios, Kirin, Fatalis, R. Celeste) y EN traducida en 5 (Rathalos, Teostra, Tigrex, Laviente, Kushala). Comportamiento/Hábitat → mayoritariamente EN traducida. Intro → descripción oficial del juego (normalmente la versión EN que cita la wiki, traducida).
- El usuario **sintetiza poco**: traduce o copia frases enteras, recorta subordinadas, elimina datos por juego, listas, especulación y referencias a rivales/dieta extensas; reordena poco.
- Tamaños: mezcla de fuentes (Fextralife Rise confirmado en un caso; otros no localizados). Debilidades: coinciden en general con las de 2–3 estrellas (Rathalos Dragón/Trueno = Fextralife MHW) [V en Rathalos].

## URLs abiertas de verdad (WebFetch)
- https://monsterhunterworld.wiki.fextralife.com/Rathalos
- https://monsterhunterworld.wiki.fextralife.com/Diablos
- https://monsterhunterrise.wiki.fextralife.com/Diablos
- https://monsterhunterwiki.org/wiki/Rathalos
- https://mhworld.kiranico.com/es/monsters
- https://mhworld.kiranico.com/es/monsters/BnetY/apceros
- https://mhworld.kiranico.com/es/monsters/BnetX/rathalos
- Bloqueadas (402): https://monsterhunter.fandom.com/wiki/Rathalos y https://monsterhunter.fandom.com/es/wiki/Rathalos

## Páginas vistas solo como fragmentos de búsqueda (no abiertas)
monsterhunter.fandom.com: /wiki/Rathalos, /es/wiki/Rathalos, /wiki/Felyne, /wiki/Khezu, /es/wiki/Khezu, /es/wiki/Gravios, /wiki/Diablos, /es/wiki/Kirin, /es/wiki/Fatalis, /es/wiki/Rathalos_Celeste, /wiki/Teostra, /wiki/Tigrex, /wiki/Laviente, /wiki/Kushala_Daora, /es/wiki/Nargacuga, /es/wiki/Nargacuga:_Ecolog%C3%ADa, /wiki/Daimyo_Hermitaur.
