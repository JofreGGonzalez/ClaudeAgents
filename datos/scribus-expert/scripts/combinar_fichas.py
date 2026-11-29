"""Combinador GENERICO de fichas de mh-content-creator (Gen5 en adelante; sustituye a combinar_fichas_genN.py).

  python combinar_fichas.py --gen 5                 -> datos_Gen5.json (todas)
  python combinar_fichas.py --gen 5 --parte 1       -> datos_Gen5_Parte1.json
  python combinar_fichas.py --gen 5 --parte 2       -> datos_Gen5_Parte2.json
  python combinar_fichas.py --gen 5 --nuevas        -> datos_Gen5_nuevas.json (solo "nueva": true)

REGLA DEL USUARIO (26/11/2026): si una generacion tiene MAS DE 50 monstruos se maqueta en DOS documentos
(Escritorio\\ClaudeGenN_Parte1.sla y ClaudeGenN_Parte2.sla) segun el campo "parte" de ORDEN_GenN.json
(valores aceptados: 1/2, "1"/"2", "parte1"/"parte2"). Si ORDEN no trae "parte", se divide por la mitad
del orden (Parte1 = primera mitad, redondeo hacia arriba). Con 50 o menos: un solo ClaudeGenN.sla.
Despues, para cada parte: generar_paginas_mh.py generar --datos datos_GenN_ParteK.json
--salida "C:\\Users\\jofre\\Desktop\\ClaudeGenN_ParteK.sla" -> ajustar_maquetacion_mh.py -> verificar_sla_scribus.py.

Ajustes (criterios de Gen3/Gen4): clase larga en 2 lineas, «Dragón anciano», Dragón con tilde,
sin partes rompibles, aviso de erratas conocidas.
"""
import argparse, json, os, re, sys

PARTIR = {'Wyvern de colmillos': 'Wyvern de\ncolmillos'}


def parte_de(o):
    v = str(o.get('parte', '')).lower().replace('parte', '').strip()
    return int(v) if v in ('1', '2') else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gen', type=int, required=True)
    ap.add_argument('--parte', type=int, choices=(1, 2))
    ap.add_argument('--nuevas', action='store_true')
    ap.add_argument('--dir', help='carpeta de fichas (por defecto Documents\\MH_Fichas\\GenN)')
    a = ap.parse_args()
    D = a.dir or r"C:\Users\jofre\Documents\MH_Fichas\Gen%d" % a.gen
    orden = sorted(json.load(open(os.path.join(D, 'ORDEN_Gen%d.json' % a.gen), encoding='utf-8')),
                   key=lambda r: r['orden'])
    total = len(orden)
    if a.parte:
        if total <= 50:
            print('AVISO: %d monstruos (<=50): segun la regla va en UN solo ClaudeGen%d.sla' % (total, a.gen), file=sys.stderr)
        if any(parte_de(o) for o in orden):
            orden = [o for o in orden if parte_de(o) == a.parte]
        else:
            mitad = (total + 1) // 2
            orden = orden[:mitad] if a.parte == 1 else orden[mitad:]
            print('AVISO: ORDEN sin campo "parte"; division por la mitad (%d/%d)' % (mitad, total - mitad), file=sys.stderr)
    elif total > 50 and not a.nuevas:
        print('AVISO: %d monstruos (>50): la regla pide dos documentos (--parte 1 y --parte 2)' % total, file=sys.stderr)
    out = []
    for o in orden:
        if a.nuevas and not o.get('nueva'):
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
        if '\n' in (e.get('intro') or '') and not e.get('maquetacion'):
            # intro en verso (poema con saltos de linea): centrada, 11 pt, como Fatalis (Gen1 p.28)
            # y Lagiacrus del Abismo (ClaudeGen3 p.48). El ajuste la deja en posicion fija.
            e['maquetacion'] = {'intro': {'x': 46.0, 'y': 104.5, 'w': 92.0, 'h': 39.0, 'align': '1', 'pt': '11'}}
            print('verso: %s' % e['nombre'], file=sys.stderr)
        blob = json.dumps(e, ensure_ascii=False)
        for pat in (r'\bSn\b', r'\bLevan\b', r'\bDragon\b'):
            if re.search(pat, blob):
                print('AVISO errata %s en %s' % (pat, e['nombre']), file=sys.stderr)
        out.append(e)
    suf = '_Parte%d' % a.parte if a.parte else ('_nuevas' if a.nuevas else '')
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos_Gen%d%s.json' % (a.gen, suf))
    json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(out), dst)


if __name__ == '__main__':
    main()
