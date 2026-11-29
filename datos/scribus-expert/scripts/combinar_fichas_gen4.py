"""Concatena las fichas de Gen4 (mh-content-creator) en el orden de ORDEN_Gen4.json
y escribe un JSON de datos junto a este script, listo para generar_paginas_mh.py.

  python combinar_fichas_gen4.py            -> datos_Gen4.json (TODAS las fichas, p. ej. 61; regeneracion completa)
  python combinar_fichas_gen4.py --nuevas   -> datos_Gen4_nuevas.json (solo las marcadas "nueva": true,
                                               para anexarlas al final con anexar_paginas_sla.py)

Ajustes que aplica (los mismos criterios que en Gen3):
- Clases que no caben en una linea de la ficha lateral (22,9 mm a 12 pt) -> 2 parrafos.
- «Dragón anciano» en minuscula, Dragón con tilde, sin partes rompibles.
- Comprueba las erratas conocidas (Sn/Levan/Dragon sin tilde) y avisa.
"""
import json, os, re, sys

D = r"C:\Users\jofre\Documents\MH_Fichas\Gen4"
PARTIR = {'Wyvern de colmillos': 'Wyvern de\ncolmillos'}
solo_nuevas = '--nuevas' in sys.argv

orden = json.load(open(os.path.join(D, 'ORDEN_Gen4.json'), encoding='utf-8'))
out = []
for o in sorted(orden, key=lambda r: r['orden']):
    if solo_nuevas and not o.get('nueva'):
        continue
    e = json.load(open(os.path.join(D, o['archivo']), encoding='utf-8'))[0]
    f = e['ficha']
    if f.get('clase') in PARTIR:
        f['clase'] = PARTIR[f['clase']]
    if f.get('clase') == 'Dragón Anciano':
        f['clase'] = 'Dragón anciano'
    f['debilidades'] = ['Dragón' if d == 'Dragon' else d for d in f.get('debilidades') or []]
    f['elementos'] = ['Dragón' if d == 'Dragon' else d for d in f.get('elementos') or []]
    e['partes_rompibles'] = None
    blob = json.dumps(e, ensure_ascii=False)
    for pat in (r'\bSn\b', r'\bLevan\b', r'\bDragon\b'):
        if re.search(pat, blob):
            print('AVISO errata %s en %s' % (pat, e['nombre']), file=sys.stderr)
    out.append(e)
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   'datos_Gen4_nuevas.json' if solo_nuevas else 'datos_Gen4.json')
json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out), dst)
