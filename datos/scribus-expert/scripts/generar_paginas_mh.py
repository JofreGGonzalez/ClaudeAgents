# -*- coding: utf-8 -*-
"""
Generador de paginas-ficha de monstruo para la plantilla "MonsterHunterScribus" (Scribus 1.6.5).

Trabaja a nivel XML (no necesita Scribus): clona la pagina modelo de un .sla existente, conserva
todos los adornos exactamente (texturas, recortes, giros) y sustituye el contenido variable con
datos de un JSON. Despues conviene pasar `verificar_sla_scribus.py` DENTRO de Scribus para
detectar/corregir desbordamientos y exportar el PDF.

SUBCOMANDOS
  extraer   Vuelca a JSON (formato de datos del generador) el contenido de una o varias paginas:
            python generar_paginas_mh.py extraer --sla "C:\\...\\Gen1.sla" --paginas 0,5 --salida datos.json
  generar   Crea un .sla nuevo (o una copia ampliada) con una pagina por monstruo del JSON:
            python generar_paginas_mh.py generar --plantilla "C:\\...\\Gen1.sla" --modelo 0 \\
                --datos datos.json --salida "C:\\...\\Nuevo.sla" [--modo nuevo|anexar] [--sobrescribir]

REGLAS DE SEGURIDAD
  * Nunca escribe en la plantilla ni en ningun fichero de PROTEGIDOS (los .sla originales del usuario).
  * Si --salida existe, se niega salvo --sobrescribir.

FORMATO DE DATOS (lista de objetos; los campos ausentes se dejan como en la pagina modelo o vacios):
{
  "nombre": "Rathalos",
  "titulo_png": "Monster Hunter/Frames/Titulo_Rathalos.png",   # relativo a --base (Escritorio) o absoluto
  "icono": "Monster Hunter/Monstruos/mhw-rathalos_icon.png",
  "estrellas": 5,                      # 0..5 en pasos de 0.5; 0 con banda_especial para dragones ancianos
  "banda_especial": null,              # null | "mundo_ardiendo" | "ciudad_llamas"
  "intro": "texto (Blackadder)",
  "secciones": [{"titulo": "Fisiología", "texto": "..."}, {"titulo": "Talento", "texto": "..."}],
  "ficha": {"clase": "Wyvern volador", "clase_icono": null,          # p.ej. "green-tea" (herbivoro)
            "elementos": ["Fuego"], "envergadura": ["±1.140,6 cm", "±2.248,6 cm"],
            "debilidades": ["Dragón", "Trueno"]},
  "partes_rompibles": "Monster Hunter/Debilidades/MHW-Rathalos.webp",   # o null
  "habitat": {"texto": "...", "iconos": ["mountains", "volcanic", "lakeRound", "rain"]},
  "comportamiento": "...",
  "pagina": " 102",                    # texto del numero de pagina (opcional)
  "cuerpo_pt": null,                   # opcional: forzar cuerpo de los textos (p.ej. 11)
  "maquetacion": {                     # OPCIONAL: geometria propia de la pagina (la rellena `extraer`)
     "intro": {"x": 44.5, "y": 98, "w": 98, "h": 39, "align": "1", "pt": "11"},
     "seccion_titulo": [{...}, {...}], "seccion_texto": [{...}, {...}],
     "habitat_texto": {...}, "comportamiento_texto": {...},
     "habitat_iconos": [[x, y], ...]   # posiciones (mm) de los iconos de habitat
  }
}
align: "0" izq, "1" centrado, "2" der, "3" justificado, "4" justificado forzado (el habitual).
"""
import os, sys, re, json, copy, struct, argparse, random
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analizar_sla import classify, story_text  # noqa: E402

PT = 72.0 / 25.4
BASE_DEF = r"C:\Users\jofre\Desktop"
PROTEGIDOS = [os.path.normcase(os.path.abspath(p)) for p in (
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen2.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4_backup_2026-11-26.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen5_Parte1.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen5_Parte2.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.pdf")]

# --- Geometria de la plantilla (mm, relativa a la pagina) -------------------------------------
ESTRELLA_X = [147.2, 155.2, 163.2, 171.2, 179.2]
ESTRELLA_Y, ESTRELLA_WH = 33.3, 7.5
FICHA_Y0, FICHA_PASO = 106.8, 5.72          # y_icono = FICHA_Y0 + n*FICHA_PASO (n = indice de parrafo)
FICHA_X_ICONO = lambda txt: min(151.5 + 1.45 * len(txt), 168.5)
CORONA_X, CORONA_WH = 148.0, 5.0
ICONO_FICHA_WH = 4.0
HABITAT_Y, HABITAT_X0, HABITAT_PASO, HABITAT_WH = 250.1, 42.0, 12.0, 10.0
ICONO_ELEMENTO = {'fuego': 'fire', 'agua': 'Water', 'trueno': 'trueno', 'rayo': 'trueno', 'hielo': 'Ice',
                  'dragon': 'dragonElement', 'dragón': 'dragonElement', 'veneno': 'PoisonStatus'}
SANGRIA = '   '   # los valores de la ficha van precedidos de 3 espacios
MAX_CAR_FICHA = 15  # ~22,9 mm a 12 pt: si sangria+valor supera esto, el valor va SIN sangria (como 'Dragón Anciano')
sangra = lambda v: v if len(SANGRIA + v) > MAX_CAR_FICHA else SANGRIA + v

RUN_TIT_FICHA = {'FONT': 'HP-Coronet Bold Italic', 'FEATURES': 'inherit underline', 'TXTULP': '50', 'TXTULW': '4', 'LANGUAGE': 'es'}
RUN_VAL_FICHA = {'FONT': 'Coronet Regular', 'LANGUAGE': 'es'}
PARA_FICHA = {'ALIGN': '0', 'LINESPMode': '1'}


# --- utilidades -------------------------------------------------------------------------------
def image_px(path):
    """(ancho, alto) en px leyendo la cabecera (PNG, WEBP, JPEG, GIF). None si no se puede."""
    try:
        with open(path, 'rb') as f:
            h = f.read(64)
            if h[:8] == b'\x89PNG\r\n\x1a\n':
                return struct.unpack('>II', h[16:24])
            if h[:4] == b'RIFF' and h[8:12] == b'WEBP':
                c = h[12:16]
                if c == b'VP8 ':
                    w, hh = struct.unpack('<HH', h[26:30]); return w & 0x3fff, hh & 0x3fff
                if c == b'VP8L':
                    b = h[21:25]; v = int.from_bytes(b, 'little')
                    return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1
                if c == b'VP8X':
                    return int.from_bytes(h[24:27], 'little') + 1, int.from_bytes(h[27:30], 'little') + 1
            if h[:2] == b'\xff\xd8':
                f.seek(2)
                while True:
                    m = f.read(2)
                    if len(m) < 2 or m[0] != 0xFF:
                        return None
                    ln = struct.unpack('>H', f.read(2))[0]
                    if m[1] in (0xC0, 0xC1, 0xC2):
                        f.read(1); hh, w = struct.unpack('>HH', f.read(4)); return w, hh
                    f.seek(ln - 2, 1)
    except Exception:
        return None
    return None


def resolve(p, base):
    if not p:
        return None
    return p if os.path.isabs(p) else os.path.normpath(os.path.join(base, p))


def pfile_for(abs_path, out_dir):
    """Ruta PFILE relativa al .sla de salida (como hace Scribus); absoluta si esta en otra unidad."""
    try:
        return os.path.relpath(abs_path, out_dir).replace('\\', '/')
    except ValueError:
        return abs_path.replace('\\', '/')


def page_items(doc, idx):
    return [o for o in doc.findall('PAGEOBJECT') if int(o.get('OwnPage')) == idx]


def rel_xy(o, page):
    return ((float(o.get('XPOS')) - float(page.get('PAGEXPOS'))) / PT,
            (float(o.get('YPOS')) - float(page.get('PAGEYPOS'))) / PT)


def role_of(o, page):
    x, y = rel_xy(o, page)
    return classify(o, x, y, float(o.get('WIDTH')) / PT, float(o.get('HEIGHT')) / PT)


def set_text(o, text, run_attrs=None, para_attrs=None, size=None):
    """Sustituye el texto de un marco conservando DefaultStyle y el formato del primer run."""
    st = o.find('StoryText')
    ds = st.find('DefaultStyle')
    first = st.find('ITEXT')
    ra = dict(run_attrs) if run_attrs is not None else ({k: v for k, v in first.attrib.items() if k != 'CH'} if first is not None else {})
    trail = st.find('trail')
    pa = dict(para_attrs) if para_attrs is not None else (dict(trail.attrib) if trail is not None else {})
    for c in list(st):
        if c is not ds:
            st.remove(c)
    if size:
        ra['FONTSIZE'] = str(size)
        if ds is not None:
            ds.set('FONTSIZE', str(size))
    # El usuario usa justificacion FORZADA (ALIGN=4) y rellena con espacios al final del texto para que
    # la ultima linea no se estire. Si el texto nuevo no trae ese relleno, se usa justificado normal
    # (ALIGN=3: ultima linea alineada a la izquierda), que da el mismo aspecto sin depender del truco.
    if text.rstrip('\n') == text.rstrip():          # no hay espacios de relleno al final
        if (ds is not None and ds.get('ALIGN') == '4') or pa.get('ALIGN') == '4':
            if ds is not None:
                ds.set('ALIGN', '3')
            pa['ALIGN'] = '3'
    paras = text.rstrip('\n').split('\n')
    for i, ptxt in enumerate(paras):
        if ptxt:
            e = ET.SubElement(st, 'ITEXT', ra); e.set('CH', ptxt)
        ET.SubElement(st, 'para' if i < len(paras) - 1 else 'trail', pa)


def set_runs(o, paragraphs, para_attrs):
    """paragraphs = [[(texto, attrs), ...], ...] -> StoryText."""
    st = o.find('StoryText')
    ds = st.find('DefaultStyle')
    for c in list(st):
        if c is not ds:
            st.remove(c)
    for i, runs in enumerate(paragraphs):
        for t, a in runs:
            if t:
                e = ET.SubElement(st, 'ITEXT', a); e.set('CH', t)
        ET.SubElement(st, 'para' if i < len(paragraphs) - 1 else 'trail', para_attrs)


def set_image(o, abs_path, out_dir, fit=True):
    o.set('PFILE', pfile_for(abs_path, out_dir))
    if not fit:
        return
    px = image_px(abs_path)
    if not px:
        return
    fw, fh = float(o.get('WIDTH')), float(o.get('HEIGHT'))
    if o.get('RATIO') == '0':                       # escalado libre al marco (como los titulos)
        sx, sy = fw / px[0], fh / px[1]
        o.set('LOCALSCX', repr(sx)); o.set('LOCALSCY', repr(sy)); o.set('LOCALX', '0'); o.set('LOCALY', '0')
    else:                                           # proporcional y centrado
        s = min(fw / px[0], fh / px[1])
        o.set('LOCALSCX', repr(s)); o.set('LOCALSCY', repr(s))
        o.set('LOCALX', repr((fw / s - px[0]) / 2)); o.set('LOCALY', repr((fh / s - px[1]) / 2))


def place(o, page, x_mm, y_mm, w_mm=None, h_mm=None):
    nx = float(page.get('PAGEXPOS')) + x_mm * PT
    ny = float(page.get('PAGEYPOS')) + y_mm * PT
    dx, dy = nx - float(o.get('XPOS')), ny - float(o.get('YPOS'))
    o.set('XPOS', repr(nx)); o.set('YPOS', repr(ny))
    for k, d in (('gXpos', dx), ('gYpos', dy)):
        if o.get(k) is not None:
            o.set(k, repr(float(o.get(k)) + d))
    if w_mm is not None:
        w, h = w_mm * PT, h_mm * PT
        o.set('WIDTH', repr(w)); o.set('HEIGHT', repr(h))
        path = 'M0 0 L%g 0 L%g %g L0 %g L0 0 Z' % (w, w, h, h)
        o.set('path', path); o.set('copath', path)


# --- EXTRAER ----------------------------------------------------------------------------------
def extraer(sla, paginas, base):
    d = ET.parse(sla).getroot().find('DOCUMENT')
    pages = d.findall('PAGE')
    sla_dir = os.path.dirname(os.path.abspath(sla))
    out = []
    for idx in paginas:
        P = pages[idx]
        items = page_items(d, idx)
        R = {}
        for o in items:
            R.setdefault(role_of(o, P), []).append(o)
        rel_base = lambda o: pfile_for(resolve(o.get('PFILE'), sla_dir), base)
        txt = lambda r: story_text(R[r][0])[0] if r in R else None
        e = {'_origen': '%s p.%d' % (os.path.basename(sla), idx + 1)}
        e['titulo_png'] = rel_base(R['titulo_imagen'][0]) if 'titulo_imagen' in R else None
        e['nombre'] = re.sub(r'^Titulo_|\.png$', '', os.path.basename(e['titulo_png'] or ''))
        e['icono'] = rel_base(R['icono_monstruo'][0]) if 'icono_monstruo' in R else None
        e['estrellas'] = len(R.get('rango_estrella', [])) + 0.5 * len(R.get('rango_media_estrella', []))
        esp = [os.path.basename(o.get('PFILE')) for o in R.get('rango_banda_especial', [])]
        e['banda_especial'] = 'mundo_ardiendo' if 'Mundo ardiendo.png' in esp else ('ciudad_llamas' if 'CiudadLlamas.png' in esp else None)
        e['intro'] = txt('intro')
        st = sorted(R.get('seccion_titulo', []), key=lambda o: float(o.get('YPOS')))
        sb = sorted(R.get('seccion_texto', []), key=lambda o: float(o.get('YPOS')))
        e['secciones'] = [{'titulo': story_text(a)[0].strip(), 'texto': story_text(b)[0]} for a, b in zip(st, sb)]
        # ficha lateral -> estructura
        f = {'clase': None, 'clase_icono': None, 'elementos': [], 'envergadura': [], 'debilidades': [], '_texto': txt('ficha_lateral')}
        cur = None
        for line in (f['_texto'] or '').split('\n'):
            s = line.strip()
            if not s:
                continue
            k = s.lower()
            if k.startswith('clase'):
                cur = 'clase'; continue
            if k.startswith('elemento'):
                cur = 'elementos'; continue
            if k.startswith('envergadura'):
                cur = 'envergadura'; continue
            if k.startswith('debilidad'):
                cur = 'debilidades'; continue
            if cur == 'clase':
                f['clase'] = s
            elif cur:
                f[cur].append(s)
        for o in R.get('ficha_icono', []):
            x, y = rel_xy(o, P)
            if y < 120:
                f['clase_icono'] = os.path.splitext(os.path.basename(o.get('PFILE')))[0]
        e['ficha'] = f
        e['partes_rompibles'] = rel_base(R['img_partes_rompibles'][0]) if 'img_partes_rompibles' in R else None
        hic = sorted(R.get('habitat_icono', []), key=lambda o: (round(float(o.get('YPOS')) / 20), float(o.get('XPOS'))))
        e['habitat'] = {'texto': txt('habitat_texto'), 'iconos': [os.path.splitext(os.path.basename(o.get('PFILE')))[0] for o in hic]}
        e['comportamiento'] = txt('comportamiento_texto')
        e['pagina'] = txt('pagnum')
        def geo(o):
            x, y = rel_xy(o, P)
            ds = o.find('StoryText/DefaultStyle')
            it = o.find('StoryText/ITEXT')
            pt = (it.get('FONTSIZE') if it is not None else None) or (ds.get('FONTSIZE') if ds is not None else None)
            return {'x': round(x, 2), 'y': round(y, 2), 'w': round(float(o.get('WIDTH')) / PT, 2),
                    'h': round(float(o.get('HEIGHT')) / PT, 2), 'align': ds.get('ALIGN') if ds is not None else None, 'pt': pt}
        mq = {}
        for r in ('intro', 'habitat_texto', 'comportamiento_texto'):
            if r in R:
                mq[r] = geo(R[r][0])
        mq['seccion_titulo'] = [geo(o) for o in st]
        mq['seccion_texto'] = [geo(o) for o in sb]
        mq['habitat_iconos'] = [[round(v, 2) for v in rel_xy(o, P)] for o in hic]
        e['maquetacion'] = mq
        e['_otros'] = [(r, story_text(o)[0][:60] if o.get('PTYPE') == '4' else o.get('PFILE')) for r, l in R.items()
                       if r.endswith('otro') for o in l]
        out.append(e)
    return out


# --- GENERAR ----------------------------------------------------------------------------------
class Prototipos:
    """Busca en la plantilla un ejemplar de cada pieza opcional para clonarla."""

    def __init__(self, doc):
        self.p = {}
        pages = doc.findall('PAGE')
        by_page = {}
        for o in doc.findall('PAGEOBJECT'):
            by_page.setdefault(int(o.get('OwnPage')), []).append(o)
        for idx, objs in by_page.items():
            P = pages[idx]
            roles = {}
            for o in objs:
                roles.setdefault(role_of(o, P), []).append(o)
            for r in ('rango_estrella', 'rango_media_estrella', 'ficha_icono', 'ficha_corona_min', 'ficha_corona_max',
                      'habitat_icono', 'img_partes_rompibles', 'ficha_partes_rompibles'):
                if r in roles and r not in self.p:
                    self.p[r] = (roles[r][0], P)
            if 'rango_banda_rojo' in roles and 'banda_rojo' not in self.p:
                self.p['banda_rojo'] = ([o for o in objs if role_of(o, P) == 'rango_banda_rojo'], P)
            esp = [o for o in roles.get('rango_banda_especial', [])]
            names = [os.path.basename(o.get('PFILE')) for o in esp]
            if 'Mundo ardiendo.png' in names and 'mundo_ardiendo' not in self.p:
                self.p['mundo_ardiendo'] = (esp, P)
            if 'CiudadLlamas.png' in names and 'ciudad_llamas' not in self.p:
                self.p['ciudad_llamas'] = (esp, P)

    def clone(self, key, page):
        """Clona manteniendo la posicion relativa original."""
        src, P = self.p[key]
        lst = src if isinstance(src, list) else [src]
        out = []
        for o in lst:
            c = copy.deepcopy(o)
            x, y = rel_xy(o, P)
            place(c, page, x, y)
            out.append(c)
        return out


def generar(a):
    plantilla = os.path.abspath(a.plantilla)
    salida = os.path.abspath(a.salida)
    if os.path.normcase(salida) in PROTEGIDOS or os.path.normcase(salida) == os.path.normcase(plantilla):
        sys.exit('ERROR: la salida no puede ser un documento original/protegido: ' + salida)
    if os.path.exists(salida) and not a.sobrescribir:
        sys.exit('ERROR: la salida ya existe (usa --sobrescribir): ' + salida)
    datos = json.load(open(a.datos, encoding='utf-8'))
    if isinstance(datos, dict):
        datos = [datos]
    base = a.base
    out_dir = os.path.dirname(salida)
    tpl_dir = os.path.dirname(plantilla)
    avisos = []

    tree = ET.parse(plantilla)
    root = tree.getroot()
    doc = root.find('DOCUMENT')
    pages = doc.findall('PAGE')
    modelo_page = pages[a.modelo]
    modelo_items = page_items(doc, a.modelo)
    proto = Prototipos(copy.deepcopy(doc))   # copia: sus PFILE se corrigen una sola vez
    paso_y = float(pages[1].get('PAGEYPOS')) - float(pages[0].get('PAGEYPOS')) if len(pages) > 1 else \
        float(doc.get('PAGEHEIGHT')) + float(doc.get('GapVertical') or 40)
    y_first = float(pages[0].get('PAGEYPOS'))
    modelo_rel = (float(modelo_page.get('PAGEXPOS')), float(modelo_page.get('PAGEYPOS')))
    modelo_copy_items = [copy.deepcopy(o) for o in modelo_items]
    hab_mod = sorted([rel_xy(o, modelo_page) for o in modelo_items if role_of(o, modelo_page) == 'habitat_icono'])
    hab_x0, hab_y = (hab_mod[0][0], max(p[1] for p in hab_mod)) if hab_mod else (HABITAT_X0, HABITAT_Y)
    modelo_page_copy = copy.deepcopy(modelo_page)

    # Reescribir PFILE de todos los objetos existentes para que sigan funcionando desde out_dir
    def fix_pfiles(objs):
        for o in objs:
            if o.get('PFILE'):
                o.set('PFILE', pfile_for(resolve(o.get('PFILE'), tpl_dir), out_dir))

    if a.modo == 'nuevo':
        for o in doc.findall('PAGEOBJECT'):
            doc.remove(o)
        for p in doc.findall('PAGE'):
            doc.remove(p)
        n0 = 0
    else:
        fix_pfiles(doc.findall('PAGEOBJECT'))
        n0 = len(pages)
    fix_pfiles(modelo_copy_items)
    for r in proto.p.values():
        fix_pfiles(r[0] if isinstance(r[0], list) else [r[0]])

    ids = [int(o.get('ItemID')) for o in root.iter('PAGEOBJECT') if o.get('ItemID')]
    next_id = [max(ids + [100000000]) + 1]

    def new_id(o):
        o.set('ItemID', str(next_id[0])); next_id[0] += 1

    # posicion de insercion de PAGE: despues del ultimo PAGE o antes del primer PAGEOBJECT
    def insert_page(pe):
        kids = list(doc)
        last_page = max([i for i, k in enumerate(kids) if k.tag == 'PAGE'], default=None)
        if last_page is None:
            first_obj = next((i for i, k in enumerate(kids) if k.tag in ('PAGEOBJECT', 'MASTEROBJECT', 'FRAMEOBJECT')), len(kids))
            doc.insert(first_obj, pe)
        else:
            doc.insert(last_page + 1, pe)

    for k, m in enumerate(datos):
        idx = n0 + k
        pe = copy.deepcopy(modelo_page_copy)
        pe.set('NUM', str(idx))
        pe.set('PAGEYPOS', repr(y_first + idx * paso_y))
        pe.set('PAGEXPOS', modelo_page_copy.get('PAGEXPOS'))
        insert_page(pe)
        nuevos = []
        # 1) clonar la pagina modelo
        for o in modelo_copy_items:
            c = copy.deepcopy(o)
            # posicion relativa a la pagina modelo -> pagina nueva
            x = (float(o.get('XPOS')) - modelo_rel[0]) / PT
            y = (float(o.get('YPOS')) - modelo_rel[1]) / PT
            r = classify(o, x, y, float(o.get('WIDTH')) / PT, float(o.get('HEIGHT')) / PT)
            if r in ('ficha_icono', 'ficha_corona_min', 'ficha_corona_max', 'habitat_icono', 'rango_estrella',
                     'rango_media_estrella', 'rango_banda_especial', 'rango_banda_rojo', 'img_partes_rompibles',
                     'ficha_partes_rompibles'):
                continue
            place(c, pe, x, y)
            c.set('_role', r)
            nuevos.append(c)
        roles = {}
        for c in nuevos:
            roles.setdefault(c.get('_role'), []).append(c)
        size = m.get('cuerpo_pt')
        nombre = m.get('nombre', '?')
        mq = m.get('maquetacion') or {}
        # 2) imagenes principales
        for key, role, fit in (('titulo_png', 'titulo_imagen', True), ('icono', 'icono_monstruo', True)):
            if m.get(key) and role in roles:
                ap = resolve(m[key], base)
                if not os.path.exists(ap):
                    avisos.append('%s: no existe %s' % (nombre, ap))
                set_image(roles[role][0], ap, out_dir, fit)
            elif role in roles:
                avisos.append('%s: sin %s -> se conserva el de la pagina modelo (MARCADOR)' % (nombre, key))
        # 3) textos simples
        for key, role in (('intro', 'intro'), ('comportamiento', 'comportamiento_texto'), ('pagina', 'pagnum')):
            if role in roles:
                v = m.get(key)
                if v is None and key != 'pagina':
                    v = '[PENDIENTE: %s de %s]' % (key, nombre)
                if v is not None:
                    set_text(roles[role][0], v, size=size if key != 'pagina' else None)
        hab = m.get('habitat') or {}
        if 'habitat_texto' in roles:
            set_text(roles['habitat_texto'][0], hab.get('texto') or '[PENDIENTE: hábitat de %s]' % nombre, size=size)
        secs = m.get('secciones') or []
        st = sorted(roles.get('seccion_titulo', []), key=lambda o: float(o.get('YPOS')))
        sb = sorted(roles.get('seccion_texto', []), key=lambda o: float(o.get('YPOS')))
        if len(secs) != len(st):
            avisos.append('%s: %d secciones en datos y %d en el modelo (se usan las del modelo)' % (nombre, len(secs), len(st)))
        for i, (t_o, b_o) in enumerate(zip(st, sb)):
            s = secs[i] if i < len(secs) else {}
            set_text(t_o, s.get('titulo') or story_text(t_o)[0].strip())
            set_text(b_o, s.get('texto') or '[PENDIENTE: texto de la sección %d de %s]' % (i + 1, nombre), size=size)
        # 4) ficha lateral + iconos alineados
        f = m.get('ficha') or {}
        paras, icons = [], []   # icons: (n_parrafo, nombre_icono, texto_linea | 'corona_min'/'corona_max')
        paras.append([('Clase Monstruo', RUN_TIT_FICHA)])
        # clase larga: "Wyvern de\ncolmillos" -> 2 parrafos, el 2.o con 4 espacios (como Bullfango en Gen1)
        cl_partes = (f.get('clase') or '[PEND.]').split('\n')
        cl = sangra(cl_partes[0]) if len(cl_partes) == 1 else SANGRIA + cl_partes[0]
        paras.append([(cl, RUN_VAL_FICHA)])
        for extra in cl_partes[1:]:
            paras.append([(SANGRIA + ' ' + extra, RUN_VAL_FICHA)])
        if f.get('clase_icono'):
            icons.append((1, f['clase_icono'], cl))
        paras.append([])
        if f.get('elementos'):
            paras.append([('Elemento', RUN_TIT_FICHA)])
            for el in f['elementos']:
                t = sangra(el)
                paras.append([(t, RUN_VAL_FICHA)])
                ic = ICONO_ELEMENTO.get(el.strip().lower())
                if ic:
                    icons.append((len(paras) - 1, ic, t))
            paras.append([])
        env = f.get('envergadura') or []
        paras.append([('Envergadura', RUN_TIT_FICHA)])
        # sin dato -> marcador visible. "[PENDIENTE]" en mayusculas no cabe en 22,9 mm a 12 pt (parte linea
        # y descuadra los iconos de debilidades): se usa "[Pendiente]" (comprobado 25/11/2026)
        for j, v in enumerate(env or ['[Pendiente]']):
            paras.append([(sangra(v) + ' ', RUN_VAL_FICHA)])
            if len(env) == 2:
                icons.append((len(paras) - 1, 'crownSmall' if j == 0 else 'crownBig', None))
        paras.append([])
        paras.append([('Debilidades', RUN_TIT_FICHA)])
        for dbl in f.get('debilidades') or ['[Pendiente]']:   # sin dato: mismo marcador que la envergadura
            t = sangra(dbl)
            paras.append([(t, RUN_VAL_FICHA)])
            ic = ICONO_ELEMENTO.get(dbl.strip().lower())
            if ic:
                icons.append((len(paras) - 1, ic, t))
        # geometria/alineacion/cuerpo propios de la pagina (si los datos los traen)
        def aplica(o, g):
            if not g:
                return
            place(o, pe, g['x'], g['y'], g['w'], g['h'])
            st_ = o.find('StoryText')
            if g.get('align') is not None:
                for el in st_:
                    if el.tag in ('DefaultStyle', 'para', 'trail'):
                        el.set('ALIGN', str(g['align']))
            if g.get('pt'):
                for el in st_:
                    if el.tag in ('DefaultStyle', 'ITEXT'):
                        el.set('FONTSIZE', str(g['pt']))
        for r in ('intro', 'habitat_texto', 'comportamiento_texto'):
            if r in roles:
                aplica(roles[r][0], mq.get(r))
        for r, lst in (('seccion_titulo', st), ('seccion_texto', sb)):
            for o, g in zip(lst, mq.get(r) or []):
                aplica(o, g)
        if 'ficha_lateral' in roles:
            set_runs(roles['ficha_lateral'][0], paras, PARA_FICHA)
        if len(paras) > 13:
            avisos.append('%s: la ficha lateral tiene %d lineas (caben ~13 en 77 mm)' % (nombre, len(paras)))
        for n, ic, t in icons:
            y = FICHA_Y0 + n * FICHA_PASO
            if ic.startswith('crown'):
                key = 'ficha_corona_min' if ic == 'crownSmall' else 'ficha_corona_max'
                c = proto.clone(key, pe)[0]
                place(c, pe, CORONA_X, y - 0.3, CORONA_WH, CORONA_WH)
            else:
                c = proto.clone('ficha_icono', pe)[0]
                place(c, pe, FICHA_X_ICONO(t), y, ICONO_FICHA_WH, ICONO_FICHA_WH)
                set_image(c, os.path.join(base, 'Monster Hunter', 'Iconos', ic + '.png'), out_dir)
            nuevos.append(c)
        # 5) rango: estrellas o banda especial
        if m.get('banda_especial'):
            nuevos += proto.clone(m['banda_especial'], pe)
        else:
            nuevos += proto.clone('banda_rojo', pe)
            est = float(m.get('estrellas') or 0)
            full = int(est)
            half = (est - full) >= 0.5
            for j in range(full):
                c = proto.clone('rango_estrella', pe)[0]
                place(c, pe, ESTRELLA_X[4 - j], ESTRELLA_Y)
                nuevos.append(c)
            if half and full < 5:
                c = proto.clone('rango_media_estrella', pe)[0]
                place(c, pe, ESTRELLA_X[4 - full], ESTRELLA_Y)
                nuevos.append(c)
        # 6) habitat iconos
        pos = mq.get('habitat_iconos') or []
        for j, ic in enumerate(hab.get('iconos') or []):
            if j >= 4 and j >= len(pos):
                avisos.append('%s: mas de 4 iconos de habitat; se omiten los sobrantes' % nombre)
                break
            c = proto.clone('habitat_icono', pe)[0]
            hx, hy = pos[j] if j < len(pos) else (hab_x0 + j * HABITAT_PASO, hab_y)
            place(c, pe, hx, hy, HABITAT_WH, HABITAT_WH)
            ap = os.path.join(base, 'Monster Hunter', 'Iconos', ic if ic.lower().endswith('.png') else ic + '.png')
            if not os.path.exists(ap):
                avisos.append('%s: icono de habitat inexistente %s' % (nombre, ap))
            set_image(c, ap, out_dir)
            nuevos.append(c)
        # 7) partes rompibles
        if m.get('partes_rompibles'):
            ct = proto.clone('ficha_partes_rompibles', pe)[0]
            ci = proto.clone('img_partes_rompibles', pe)[0]
            place(ct, pe, 150.5, 184.0)
            place(ci, pe, 150.0, 192.0)
            set_image(ci, resolve(m['partes_rompibles'], base), out_dir)
            nuevos += [ct, ci]
        # 8) fijar pagina e IDs y anadir al documento (en el orden de apilado del modelo + nuevos encima)
        for c in nuevos:
            c.attrib.pop('_role', None)
            c.set('OwnPage', str(idx))
            new_id(c)
            c.set('NEXTITEM', '-1') if c.get('NEXTITEM') is not None else None
            c.set('BACKITEM', '-1') if c.get('BACKITEM') is not None else None
            doc.append(c)
    doc.set('ANZPAGES', str(len(doc.findall('PAGE'))))
    # mover elementos no-PAGEOBJECT que hubieran quedado detras de los objetos? (Scribus tolera el orden)
    ET.indent(tree, space='    ') if hasattr(ET, 'indent') else None
    os.makedirs(out_dir, exist_ok=True)
    tree.write(salida, encoding='UTF-8', xml_declaration=True)
    print('Escrito', salida, '| paginas', doc.get('ANZPAGES'))
    for av in avisos:
        print('AVISO:', av)
    return avisos


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest='cmd', required=True)
    e = sp.add_parser('extraer')
    e.add_argument('--sla', required=True)
    e.add_argument('--paginas', help='indices 0-based separados por comas (por defecto todas)')
    e.add_argument('--salida', required=True)
    e.add_argument('--base', default=BASE_DEF)
    g = sp.add_parser('generar')
    g.add_argument('--plantilla', required=True)
    g.add_argument('--modelo', type=int, default=0, help='indice 0-based de la pagina modelo (por defecto 0)')
    g.add_argument('--datos', required=True)
    g.add_argument('--salida', required=True)
    g.add_argument('--modo', choices=('nuevo', 'anexar'), default='nuevo')
    g.add_argument('--base', default=BASE_DEF, help='carpeta que contiene "Monster Hunter" (rutas relativas de los datos)')
    g.add_argument('--sobrescribir', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'extraer':
        n = len(ET.parse(a.sla).getroot().find('DOCUMENT').findall('PAGE'))
        pags = [int(v) for v in a.paginas.split(',')] if a.paginas else list(range(n))
        res = extraer(a.sla, pags, a.base)
        if os.path.normcase(os.path.abspath(a.salida)) in PROTEGIDOS:
            sys.exit('ERROR: salida protegida')
        json.dump(res, open(a.salida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('Extraidas', len(res), 'paginas ->', a.salida)
    else:
        generar(a)


if __name__ == '__main__':
    main()
