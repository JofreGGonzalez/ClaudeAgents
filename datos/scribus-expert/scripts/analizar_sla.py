# -*- coding: utf-8 -*-
"""
Analizador de documentos Scribus (.sla) - plantilla "Monster Hunter" (fichas de monstruo A4).

Uso (Python 3 normal, NO necesita Scribus; solo lectura del .sla):
    python analizar_sla.py "C:\\ruta\\doc.sla" [--json salida.json] [--paginas 0,5,7] [--roles] [--resumen]

  --resumen   Documento, colores, estilos, capas, maestras, fuentes y ficheros enlazados (con existencia en disco).
  --roles     Por cada pagina, lista de marcos clasificados por rol (ver ROLES en la ficha de plantilla).
  --json F    Vuelca todo (documento + paginas + marcos con rol, texto y fuentes) a un JSON.
  --paginas   Indices de pagina 0-based a mostrar con --roles (por defecto todas).

Nunca escribe en el .sla. Las medidas de salida estan en mm y relativas a la esquina superior
izquierda de la pagina (las coordenadas del .sla son absolutas en pt sobre el "lienzo").
"""
import sys, os, re, json, argparse, collections
import xml.etree.ElementTree as ET

PT2MM = 25.4 / 72.0


def mm(v):
    return round(float(v) * PT2MM, 2)


def story_text(o):
    """Devuelve (texto, lista de runs) de un marco de texto. '\n' = parrafo, '\u2028' = salto de linea."""
    st = o.find('StoryText')
    if st is None:
        return '', []
    parts, runs = [], []
    for c in st:
        if c.tag == 'ITEXT':
            parts.append(c.get('CH', ''))
            runs.append({k: v for k, v in c.attrib.items()})
        elif c.tag == 'para':
            parts.append('\n')
        elif c.tag == 'breakline':
            parts.append('\u2028')
        elif c.tag == 'tab':
            parts.append('\t')
        elif c.tag == 'var' and c.get('name') == 'pgno':
            parts.append('<#PAGENUM>')
    return ''.join(parts), runs


def classify(o, x, y, w, h):
    """Asigna un rol a un PAGEOBJECT de la plantilla Monster Hunter. Tolerancias de +-4 mm."""
    t = o.get('PTYPE')
    pf = (o.get('PFILE') or '').replace('\\', '/')
    base = os.path.basename(pf)
    near = lambda a, b, tol=4: abs(a - b) <= tol
    if t == '2':
        if base == 'undefined - Imgur.png':
            return 'fondo_pergamino'
        if base == 'Sin título-5.jpg':
            return 'fondo_oval_dragon'
        if base.startswith('Sprite-0002'):
            return 'adorno_esquina'
        if base.startswith('Titulo_'):
            return 'titulo_imagen'
        if '/Monstruos/' in pf:
            return 'icono_monstruo'
        if '/Debilidades/' in pf:
            return 'img_partes_rompibles'
        if base in ('Bookmarkt.png',):
            return 'rango_marcapaginas'
        if base == 'pngwing.com (60)InvertidoViejo.png':
            return 'rango_banda_textura'
        if base == '1777832_7468_Red.png':
            return 'rango_banda_rojo' if w > 20 else 'rango_marcapaginas_rojo'
        if base in ('FondoNubes.png', 'CiudadLlamas.png', 'Mundo ardiendo.png'):
            return 'rango_banda_especial'
        if base in ('star.png', 'starHalf.png'):
            return 'rango_estrella' if base == 'star.png' else 'rango_media_estrella'
        if base in ('crownSmall.png', 'crownBig.png'):
            return 'ficha_corona_min' if 'Small' in base else 'ficha_corona_max'
        if '/Iconos/' in pf and w <= 6 and x > 140:
            return 'ficha_icono'          # elemento, debilidad, estado o clase (herbivoro...)
        if '/Iconos/' in pf and near(w, 10, 1.5) and y > 225:
            return 'habitat_icono'
        return 'imagen_otra'
    if t == '6':
        if near(x, 140) and near(y, 33):
            return 'rango_banda_fondo'
        return 'poligono_otro'
    if t == '4':
        txt, runs = story_text(o)
        fonts = {r.get('FONT') for r in runs}
        ds = o.find('StoryText/DefaultStyle')
        dsf = ds.get('FONT') if ds is not None else None
        s = txt.strip()
        if near(x, 102, 2) and near(y, 270, 2) and h < 6.5:
            return 'pagnum_fondo'
        if near(x, 101.5, 2) and near(y, 269.3, 2):
            return 'pagnum'
        if w < 5 and s in ('´', "'", '`'):
            return 'tilde_habitat'
        if x > 145 and y < 120 and w < 30:
            return 'ficha_lateral'
        if x > 145 and 170 < y < 200 and 'Rompibles' in s:
            return 'ficha_partes_rompibles'
        if 'Blackadder ITC Regular' in fonts or dsf == 'Blackadder ITC Regular':
            if y < 130:
                return 'intro'
        is_head = h < 9 and ('HP-Coronet Bold Italic' in fonts or dsf == 'HP-Coronet Bold Italic')
        if y > 205:
            if x < 95:
                return 'habitat_titulo' if is_head else 'habitat_texto'
            return 'comportamiento_titulo' if is_head else 'comportamiento_texto'
        if 120 < y < 215 and x < 100:
            return 'seccion_titulo' if is_head else 'seccion_texto'
        return 'texto_otro'
    return 'otro_ptype' + str(t)


def analyze(path):
    root = ET.parse(path).getroot()
    d = root.find('DOCUMENT')
    sla_dir = os.path.dirname(os.path.abspath(path))
    doc = {k: d.get(k) for k in ('ANZPAGES', 'PAGEWIDTH', 'PAGEHEIGHT', 'PAGESIZE', 'ORIENTATION', 'BOOK',
                                 'BORDERLEFT', 'BORDERRIGHT', 'BORDERTOP', 'BORDERBOTTOM',
                                 'BleedTop', 'BleedBottom', 'BleedLeft', 'BleedRight', 'FIRSTNUM',
                                 'DFONT', 'DSIZE', 'LANGUAGE', 'HCMS', 'DPPr', 'DPIn', 'DPInCMYK', 'BASEGRID')}
    doc['version'] = root.get('Version')
    doc['page_mm'] = (mm(d.get('PAGEWIDTH')), mm(d.get('PAGEHEIGHT')))
    doc['colors'] = [c.attrib for c in d.findall('COLOR')]
    doc['para_styles'] = [c.attrib for c in d.findall('STYLE')]
    doc['char_styles'] = [c.attrib for c in d.findall('CHARSTYLE')]
    doc['line_styles'] = [c.get('Name') for c in d.findall('MultiLine')]
    doc['table_styles'] = [c.attrib for c in d.findall('TableStyle')]
    doc['cell_styles'] = [c.attrib for c in d.findall('CellStyle')]
    doc['layers'] = [c.attrib for c in d.findall('LAYERS')]
    doc['masters'] = [{'NAM': m.get('NAM'), 'LEFT': m.get('LEFT')} for m in d.findall('MASTERPAGE')]
    doc['master_items'] = len(d.findall('MASTEROBJECT'))
    pdf = d.find('PDF')
    doc['pdf'] = dict(pdf.attrib) if pdf is not None else {}
    doc['sections'] = [s.attrib for s in d.findall('Sections/Section')]

    pages = d.findall('PAGE')
    out_pages = []
    for i, p in enumerate(pages):
        out_pages.append({'index': i, 'master': p.get('MNAM'), 'x0': float(p.get('PAGEXPOS')),
                          'y0': float(p.get('PAGEYPOS')), 'items': []})
    fonts = collections.Counter()
    files = collections.Counter()
    for idx, o in enumerate(d.findall('PAGEOBJECT')):
        pg = int(o.get('OwnPage'))
        P = out_pages[pg] if 0 <= pg < len(out_pages) else None
        x0 = P['x0'] if P else 0
        y0 = P['y0'] if P else 0
        x = mm(float(o.get('XPOS')) - x0)
        y = mm(float(o.get('YPOS')) - y0)
        w = mm(o.get('WIDTH'))
        h = mm(o.get('HEIGHT'))
        it = {'idx': idx, 'ItemID': o.get('ItemID'), 'name': o.get('ANNAME'), 'ptype': o.get('PTYPE'),
              'x': x, 'y': y, 'w': w, 'h': h, 'rot': float(o.get('ROT') or 0),
              'fill': o.get('PCOLOR'), 'line': o.get('PCOLOR2'), 'linew': o.get('PWIDTH'),
              'layer': o.get('LAYER'), 'next': o.get('NEXTITEM'), 'back': o.get('BACKITEM')}
        if o.get('PTYPE') == '2':
            pf = o.get('PFILE') or ''
            it.update({'pfile': pf, 'scx': float(o.get('LOCALSCX') or 1), 'scy': float(o.get('LOCALSCY') or 1),
                       'offx': float(o.get('LOCALX') or 0), 'offy': float(o.get('LOCALY') or 0),
                       'scaletype': o.get('SCALETYPE'), 'ratio': o.get('RATIO')})
            if pf:
                ap = pf if os.path.isabs(pf) else os.path.join(sla_dir, pf)
                it['exists'] = os.path.exists(ap)
                files[pf] += 1
        if o.get('PTYPE') == '4':
            txt, runs = story_text(o)
            ds = o.find('StoryText/DefaultStyle')
            it['text'] = txt
            it['defstyle'] = dict(ds.attrib) if ds is not None else {}
            it['columns'] = o.get('COLUMNS')
            it['text_dist_LTBR'] = [o.get('EXTRA'), o.get('TEXTRA'), o.get('BEXTRA'), o.get('REXTRA')]
            for r in runs:
                fonts[r.get('FONT') or it['defstyle'].get('FONT') or doc['DFONT']] += 1
            it['runs'] = [{k: r[k] for k in r if k != 'CH'} | {'len': len(r.get('CH', ''))} for r in runs]
        it['role'] = classify(o, x, y, w, h)
        if P:
            P['items'].append(it)
    doc['fonts_used'] = dict(fonts)
    doc['linked_files'] = dict(files)
    return doc, out_pages


def page_summary(p):
    roles = collections.defaultdict(list)
    for it in p['items']:
        roles[it['role']].append(it)
    s = {'index': p['index']}
    ic = roles.get('icono_monstruo')
    s['icono'] = ic[0]['pfile'] if ic else None
    ti = roles.get('titulo_imagen')
    s['titulo_img'] = ti[0]['pfile'] if ti else None
    s['nombre'] = re.sub(r'^Titulo_|\.png$', '', os.path.basename(s['titulo_img'])) if s['titulo_img'] else None
    s['estrellas'] = len(roles.get('rango_estrella', [])) + 0.5 * len(roles.get('rango_media_estrella', []))
    s['banda_especial'] = [os.path.basename(i['pfile']) for i in roles.get('rango_banda_especial', [])]
    s['n_secciones'] = len(roles.get('seccion_titulo', []))
    s['secciones'] = [i['text'].strip() for i in sorted(roles.get('seccion_titulo', []), key=lambda i: i['y'])]
    s['habitat_iconos'] = [os.path.basename(i['pfile']) for i in sorted(roles.get('habitat_icono', []), key=lambda i: (i['y'] // 5, i['x']))]
    s['ficha_iconos'] = [(round(i['y'], 1), os.path.basename(i['pfile'])) for i in sorted(roles.get('ficha_icono', []), key=lambda i: i['y'])]
    s['partes_rompibles'] = [i['pfile'] for i in roles.get('img_partes_rompibles', [])]
    fl = roles.get('ficha_lateral')
    s['ficha_texto'] = fl[0]['text'] if fl else None
    pn = roles.get('pagnum')
    s['pagnum'] = pn[0]['text'].strip() if pn else None
    s['desconocidos'] = [(i['role'], i['ptype'], i['x'], i['y'], i['w'], i['h'], i.get('pfile') or (i.get('text') or '')[:40])
                         for i in p['items'] if i['role'].endswith('otro') or i['role'].startswith('otro')]
    s['n_items'] = len(p['items'])
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('sla')
    ap.add_argument('--json')
    ap.add_argument('--paginas')
    ap.add_argument('--roles', action='store_true')
    ap.add_argument('--resumen', action='store_true')
    ap.add_argument('--fichas', action='store_true', help='resumen de contenido por pagina (monstruo)')
    a = ap.parse_args()
    doc, pages = analyze(a.sla)
    sel = set(int(v) for v in a.paginas.split(',')) if a.paginas else None
    if a.resumen:
        print('Version', doc['version'], '| paginas', doc['ANZPAGES'], '| tamano mm', doc['page_mm'], doc['PAGESIZE'],
              '| margenes pt', doc['BORDERLEFT'], doc['BORDERRIGHT'], doc['BORDERTOP'], doc['BORDERBOTTOM'],
              '| sangrado', doc['BleedTop'], '| BOOK', doc['BOOK'])
        print('Maestras', doc['masters'], 'objetos en maestras:', doc['master_items'])
        print('Capas', [l['NAME'] for l in doc['layers']])
        print('Estilos parrafo', [s['NAME'] for s in doc['para_styles']], '| caracter', [s['CNAME'] for s in doc['char_styles']])
        print('Colores', len(doc['colors']))
        print('Fuentes usadas (runs)', doc['fonts_used'])
        missing = [f for p in pages for it in p['items'] if it.get('pfile') and not it.get('exists') for f in [it['pfile']]]
        print('Ficheros enlazados', len(doc['linked_files']), '| referencias rotas', len(missing), sorted(set(missing)))
        print('Roles', collections.Counter(it['role'] for p in pages for it in p['items']))
    if a.fichas:
        for p in pages:
            if sel and p['index'] not in sel:
                continue
            print(json.dumps(page_summary(p), ensure_ascii=False))
    if a.roles:
        for p in pages:
            if sel and p['index'] not in sel:
                continue
            print('--- pagina', p['index'] + 1, '(indice', p['index'], ')')
            for it in sorted(p['items'], key=lambda i: (i['y'], i['x'])):
                extra = os.path.basename(it.get('pfile', '')) if it['ptype'] == '2' else (it.get('text', '')[:50].replace('\n', '|'))
                print('  %-24s T%s x=%6.1f y=%6.1f w=%6.1f h=%6.1f rot=%4.0f %s' % (it['role'], it['ptype'], it['x'], it['y'], it['w'], it['h'], it['rot'], extra))
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as fh:
            json.dump({'doc': doc, 'pages': pages, 'resumen': [page_summary(p) for p in pages]}, fh, ensure_ascii=False, indent=1)
        print('JSON escrito en', a.json)


if __name__ == '__main__':
    main()
