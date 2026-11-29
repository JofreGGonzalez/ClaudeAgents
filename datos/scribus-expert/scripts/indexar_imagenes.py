# -*- coding: utf-8 -*-
"""
Indexa la carpeta de recursos "Monster Hunter" y construye un indice monstruo -> archivos.

Uso:
    python indexar_imagenes.py [--recursos "C:\\Users\\jofre\\Desktop\\Monster Hunter"]
                               [--sla Gen1.sla Gen2.sla Gen3.sla]
                               [--salida C:\\Users\\jofre\\.claude\\scribus-expert\\MonsterHunter_imagenes]
Genera <salida>.json y <salida>.csv (UTF-8 con BOM para Excel, separador ';').

Las rutas se guardan RELATIVAS a la carpeta que contiene "Monster Hunter" (el Escritorio), igual que en los .sla
(p. ej. "Monster Hunter/Monstruos/mhw-rathalos_icon.png"). Pillow es opcional (si esta, anota tamanos en px).
"""
import os, re, sys, json, csv, argparse, unicodedata, collections
import xml.etree.ElementTree as ET

DEF_RECURSOS = r"C:\Users\jofre\Desktop\Monster Hunter"
DEF_SLAS = [r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen%d.sla" % i for i in (1, 2, 3)]
DEF_SALIDA = r"C:\Users\jofre\.claude\scribus-expert\MonsterHunter_imagenes"
IMG_EXT = ('.png', '.webp', '.jpg', '.jpeg', '.jfif')

# Adjetivos de variante ES -> EN (en espanol van detras, en ingles delante: "Rathalos Celeste" -> "Azure Rathalos")
ADJ = {'celeste': 'azure', 'plateado': 'silver', 'dorado': 'gold', 'dorada': 'gold', 'rosado': 'pink', 'rosa': 'pink',
       'negro': 'black', 'negra': 'black', 'blanco': 'white', 'blanca': 'white', 'rojo': 'red', 'roja': 'red',
       'verde': 'green', 'azul': 'blue', 'morado': 'purple', 'morada': 'purple', 'ciruela': 'plum',
       'esmeralda': 'emerald', 'cobre': 'copper', 'oxidado': 'rusted', 'furioso': 'furious', 'carmesi': 'crimson',
       'palido': 'pale', 'cicatrizado': 'scarred', 'glacial': 'glacial', 'arena': 'sand', 'jade': 'jade', 'rubi': 'ruby',
       'apex': 'apex', 'magma': 'magma', 'fulgureo': 'fulgur', 'abisal': 'abyssal', 'marfil': 'ivory',
       'purpura': 'purple', 'ebano': 'ebony', 'elevado': 'risen', 'bruto': 'brute', 'fundido': 'molten',
       'acidico': 'acidic', 'estigio': 'stygian', 'feroz': 'savage', 'gran': 'great', 'coralino': 'coral',
       'violeta': 'violet', 'ancestral': 'ancestral', 'nebula': 'nebula', 'aurora': 'aurora', 'primordial': 'primordial'}
# Equivalencias de nombre propio ES -> EN conocidas (ampliable)
NOMBRES = {'camaleones': 'chameleos', 'reinavespoide': 'vespoidqueen', 'graninsectotrueno': 'greatthunderbug',
           'ceanatauro': 'ceanataur', 'hermitauro': 'hermitaur', 'giadromo': 'giadrome', 'epitome': 'epioth',
           'pez': 'fish', 'hipnocatrice': 'hypnocatrice', 'reyshakalaka': 'kingshakalaka',
           'ceanataurshogundeterra': 'terrashogunceanataur'}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]', '', s.lower())


def es_to_en_key(nombre):
    """'Rathalos Celeste' / 'RathalosCeleste' -> 'azurerathalos' (heuristico)."""
    words = re.findall(r'[A-ZÁÉÍÓÚÑ]?[a-záéíóúñ]+|[A-Z]+(?![a-z])|\d+', nombre) or [nombre]
    base, adjs = [], []
    for w in words:
        n = norm(w)
        if n in ADJ:
            adjs.append(ADJ[n])
        else:
            base.append(n)
    if base and base[0] == 'reina':          # "Reina Seltas" -> "Seltas Queen"
        base = base[1:] + ['queen']
    k = ''.join(adjs) + ''.join(base)
    return NOMBRES.get(norm(nombre), k)


def especie_base(nombre):
    """Nombre sin adjetivos de variante ni sufijos (para sugerir un icono aproximado)."""
    words = re.findall(r'[A-ZÁÉÍÓÚÑ]?[a-záéíóúñ]+|[A-Z]+(?![a-z])|\d+', nombre) or [nombre]
    return ''.join(norm(w) for w in words if norm(w) not in ADJ and norm(w) not in ('reina', 'de', 'del', 'la', 'el'))


def name_from_icon(fname):
    """Extrae el nombre del monstruo del nombre de archivo de un icono."""
    b = os.path.splitext(fname)[0]
    b = re.sub(r'\s*\(\d+\)$', '', b)
    m = re.match(r'^(mhw|mhwi)-(.+?)_icon\d*(_Fondo)?$', b, re.I)              # mhw-azure_rathalos_icon2
    if m:
        return m.group(2).replace('_', ' '), m.group(1).upper()
    m = re.match(r'^([A-Za-z0-9]+)-Icono_(.+)$', b)                               # MH4U-Icono_Khezu_Rojo
    if m:
        return m.group(2).replace('_', ' '), m.group(1)
    m = re.match(r'^([A-Za-z0-9]+)-(.+?)_Icono$', b)                              # MHFG-Lao-Shan_Lung_Gris_Icono
    if m:
        return m.group(2).replace('_', ' '), m.group(1)
    m = re.match(r'^([A-Za-z0-9]+)[-_](.+?)_Icon$', b)                            # MH4U-Seltas_Queen_Icon
    if m:
        return m.group(2).replace('_', ' '), m.group(1)
    m = re.match(r'^(.+?)_Icon_by_.*$', b)                                        # Vespoid_Queen_Icon_by_...
    if m:
        return m.group(1).replace('_', ' '), 'fan'
    return b.replace('_', ' '), ''


def px(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--recursos', default=DEF_RECURSOS)
    ap.add_argument('--sla', nargs='*', default=DEF_SLAS)
    ap.add_argument('--salida', default=DEF_SALIDA)
    a = ap.parse_args()
    R = a.recursos
    base_dir = os.path.dirname(R.rstrip('\\/'))
    rel = lambda p: os.path.relpath(p, base_dir).replace('\\', '/')

    M = collections.defaultdict(lambda: {'nombres': set(), 'titulo': None, 'iconos': [], 'partes_rompibles': None,
                                         'db': None, 'usado_en': [], 'icono_usado': set()})
    # 1) Titulos
    for f in sorted(os.listdir(os.path.join(R, 'Frames'))):
        if f.startswith('Titulo_') and f.lower().endswith('.png') and len(f) > len('Titulo_.png'):
            nom = f[len('Titulo_'):-4]
            k = es_to_en_key(nom)
            M[k]['nombres'].add(nom)
            M[k]['titulo'] = rel(os.path.join(R, 'Frames', f))
            M[k].setdefault('alias', set()).add(norm(nom))
    # 2) Partes rompibles
    for f in sorted(os.listdir(os.path.join(R, 'Debilidades'))):
        if f.lower().endswith(IMG_EXT):
            nom = re.sub(r'^MHW-', '', os.path.splitext(f)[0]).replace('_', ' ')
            M[norm(nom)]['partes_rompibles'] = rel(os.path.join(R, 'Debilidades', f))
            M[norm(nom)]['nombres'].add(nom)
    # 3) Iconos
    mon = os.path.join(R, 'Monstruos')
    for root, ds, fs in os.walk(mon):
        if 'EXTRAS' in root or '.github' in root:
            continue
        for f in fs:
            if not f.lower().endswith(IMG_EXT) or f.startswith('MH-Wilds-Monster-Icons'):
                continue
            p = os.path.join(root, f)
            sub = os.path.relpath(root, mon).replace('\\', '/')
            if sub.startswith('PNG - MHWilds'):
                nom, juego = os.path.splitext(f)[0].replace('-', ' '), 'MHWilds:' + sub.split('/')[-1]
            else:
                nom, juego = name_from_icon(f)
            fuente = 'curado' if sub == '.' else ('wilds_athemwulf' if sub.startswith('PNG - MHWilds') else 'monster-hunter-DB')
            k = norm(nom)
            sz = px(p)
            M[k]['nombres'].add(nom)
            M[k]['iconos'].append({'ruta': rel(p), 'juego': juego, 'fuente': fuente, 'px': sz})
    # 4) Base de datos monster-hunter-DB (nombres EN, tipo, elementos, debilidades)
    dbp = os.path.join(mon, 'monster-hunter-DB-master', 'monsters.json')
    if os.path.exists(dbp):
        for m in json.load(open(dbp, encoding='utf-8'))['monsters']:
            k = norm(m['name'])
            M[k]['db'] = {'name': m['name'], 'type': m.get('type'), 'isLarge': m.get('isLarge'),
                          'elements': m.get('elements') or [], 'ailments': m.get('ailments') or [],
                          'weakness': m.get('weakness') or [], 'games': [g.get('game') for g in m.get('games', [])]}
            M[k]['nombres'].add(m['name'])
    # 5) Uso real en los .sla (verdad de campo: titulo <-> icono)
    for s in a.sla:
        if not os.path.exists(s):
            continue
        d = ET.parse(s).getroot().find('DOCUMENT')
        pages = collections.defaultdict(dict)
        for o in d.findall('PAGEOBJECT'):
            pf = (o.get('PFILE') or '').replace('\\', '/')
            pg = int(o.get('OwnPage'))
            if '/Frames/Titulo_' in pf:
                pages[pg]['titulo'] = pf
            elif '/Monstruos/' in pf:
                pages[pg]['icono'] = pf
            elif '/Debilidades/' in pf:
                pages[pg]['pr'] = pf
        doc = os.path.splitext(os.path.basename(s))[0].split()[-1]
        for pg, v in pages.items():
            if 'titulo' not in v:
                continue
            nom = os.path.basename(v['titulo'])[7:-4]
            k = es_to_en_key(nom)
            if 'icono' in v:
                ik = norm(name_from_icon(os.path.basename(v['icono']))[0]) if '/PNG - MHWilds' not in v['icono'] else norm(os.path.basename(v['icono'])[:-4])
                if ik != k and ik in M and not M[k]['iconos'] and 'interrogante' not in ik:
                    # el titulo (ES) y el icono (EN) no casan por nombre: fusionar la entrada del icono en la del titulo
                    src = M.pop(ik)
                    M[k]['nombres'] |= src['nombres']
                    M[k]['iconos'] += src['iconos']
                    M[k]['db'] = M[k]['db'] or src['db']
                    M[k]['partes_rompibles'] = M[k]['partes_rompibles'] or src['partes_rompibles']
                M[k]['icono_usado'].add(v['icono'])
            M[k]['usado_en'].append('%s p.%d' % (doc, pg + 1))
            if 'pr' in v:
                M[k]['partes_rompibles'] = v['pr']

    # 6) Preferencia de icono: el ya usado > curado (raiz Monstruos) > Wilds FLAT PNG > DB por resolucion
    def score(ic):
        w = (ic['px'] or (0, 0))[0]
        pri = {'curado': 3, 'wilds_athemwulf': 2, 'monster-hunter-DB': 1}[ic['fuente']]
        if ic['fuente'] == 'wilds_athemwulf' and not ic['juego'].endswith('FLAT PNG'):
            pri = 1.5
        return (pri, w)

    out = []
    for k, v in list(M.items()):
        if not (v['titulo'] or v['iconos'] or v['partes_rompibles']):
            continue
        icons = sorted(v['iconos'], key=score, reverse=True)
        usado = sorted(v['icono_usado'])
        pref = usado[0] if usado else (icons[0]['ruta'] if icons else None)
        metodo = 'usado_en_sla' if usado else ('nombre' if icons else '')
        if not pref and v['titulo']:
            nb = especie_base(sorted(v['nombres'])[0])
            cand = M.get(nb) or next((M[x] for x in sorted(M) if len(nb) >= 4 and x.endswith(nb) and M[x]['iconos']), None)
            if cand and cand['iconos']:
                pref = sorted(cand['iconos'], key=score, reverse=True)[0]['ruta']
                metodo = 'APROXIMADO_especie_base(' + nb + ')'
        pref_px = next((i['px'] for i in icons if i['ruta'] == pref), None)
        out.append({'clave': k, 'nombres': sorted(v['nombres']), 'titulo_png': v['titulo'],
                    'icono_preferido': pref, 'icono_preferido_px': pref_px, 'metodo_icono': metodo,
                    'iconos': icons, 'partes_rompibles': v['partes_rompibles'], 'db': v['db'],
                    'usado_en': v['usado_en']})
    out.sort(key=lambda e: e['clave'])
    meta = {'base_dir': base_dir, 'nota': 'Rutas relativas a base_dir, como en los .sla. Generado por indexar_imagenes.py',
            'n_monstruos': len(out), 'n_con_titulo': sum(1 for e in out if e['titulo_png']),
            'n_con_icono': sum(1 for e in out if e['icono_preferido']),
            'n_titulo_sin_icono': sum(1 for e in out if e['titulo_png'] and not e['icono_preferido']),
            'n_icono_aproximado': sum(1 for e in out if e['metodo_icono'].startswith('APROX'))}
    with open(a.salida + '.json', 'w', encoding='utf-8') as fh:
        json.dump({'meta': meta, 'monstruos': out}, fh, ensure_ascii=False, indent=1)
    with open(a.salida + '.csv', 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh, delimiter=';')
        w.writerow(['clave', 'nombres', 'titulo_png', 'icono_preferido', 'metodo_icono', 'icono_px', 'n_iconos_alternativos',
                    'iconos_alternativos', 'partes_rompibles', 'db_nombre_en', 'db_tipo', 'db_elementos',
                    'db_debilidades', 'usado_en'])
        for e in out:
            db = e['db'] or {}
            alts = [i['ruta'] for i in e['iconos'] if i['ruta'] != e['icono_preferido']]
            w.writerow([e['clave'], ' | '.join(e['nombres']), e['titulo_png'] or '', e['icono_preferido'] or '', e['metodo_icono'],
                        'x'.join(map(str, e['icono_preferido_px'])) if e['icono_preferido_px'] else '',
                        len(alts), ' | '.join(alts), e['partes_rompibles'] or '', db.get('name', ''), db.get('type', ''),
                        ','.join(db.get('elements', [])), ','.join(db.get('weakness', [])), ', '.join(e['usado_en'])])
    print(json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
