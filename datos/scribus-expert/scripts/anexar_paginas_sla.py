"""Anexa al final de un .sla las paginas de otro .sla (misma configuracion: ambos generados desde la
plantilla Gen1 con generar_paginas_mh.py), SIN tocar las paginas existentes. Python normal (sin Scribus).

  python anexar_paginas_sla.py --base "C:\\...\\ClaudeGen4.sla" --extra "C:\\...\\nuevas.sla" --salida "C:\\...\\resultado.sla"

- Copia PAGE y PAGEOBJECT de --extra: renumera NUM/OwnPage, desplaza PAGEYPOS/YPOS/gYpos al hueco
  siguiente y asigna ItemID nuevos unicos. Los PFILE se reescriben relativos a la carpeta de --salida.
- Se niega a escribir sobre los originales protegidos o sobre un archivo existente (salvo --sobrescribir).
Usado el 26/11/2026 para anexar las p.58-61 a ClaudeGen4.sla (preferible a --modo anexar de
generar_paginas_mh.py cuando las paginas del documento base ya han sido recolocadas por el ajuste:
la clasificacion de roles por posicion de la pagina modelo dejaria de ser fiable).
"""
import argparse, copy, os, sys
import xml.etree.ElementTree as ET

PROTEGIDOS = [os.path.normcase(os.path.abspath(p)) for p in (
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen2.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4_backup_2026-11-26.sla")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True)
    ap.add_argument('--extra', required=True)
    ap.add_argument('--salida', required=True)
    ap.add_argument('--sobrescribir', action='store_true')
    a = ap.parse_args()
    sal = os.path.abspath(a.salida)
    if os.path.normcase(sal) in PROTEGIDOS or os.path.normcase(sal) in (
            os.path.normcase(os.path.abspath(a.base)), os.path.normcase(os.path.abspath(a.extra))):
        sys.exit('ERROR: salida protegida o igual a una entrada')
    if os.path.exists(sal) and not a.sobrescribir:
        sys.exit('ERROR: la salida ya existe')
    tb = ET.parse(a.base); rb = tb.getroot(); db = rb.find('DOCUMENT')
    de = ET.parse(a.extra).getroot().find('DOCUMENT')
    pb, pe = db.findall('PAGE'), de.findall('PAGE')
    n0 = len(pb)
    paso = float(pb[1].get('PAGEYPOS')) - float(pb[0].get('PAGEYPOS'))
    dy = (float(pb[0].get('PAGEYPOS')) + n0 * paso) - float(pe[0].get('PAGEYPOS'))
    dx = float(pb[0].get('PAGEXPOS')) - float(pe[0].get('PAGEXPOS'))
    ids = [int(o.get('ItemID')) for o in rb.iter('PAGEOBJECT') if o.get('ItemID')]
    nid = max(ids) + 1
    edir, sdir = os.path.dirname(os.path.abspath(a.extra)), os.path.dirname(sal)
    bdir = os.path.dirname(os.path.abspath(a.base))
    kids = list(db)
    ip = max(i for i, k in enumerate(kids) if k.tag == 'PAGE') + 1
    for k, p in enumerate(pe):
        c = copy.deepcopy(p)
        c.set('NUM', str(n0 + k))
        c.set('PAGEYPOS', repr(float(p.get('PAGEYPOS')) + dy))
        c.set('PAGEXPOS', repr(float(p.get('PAGEXPOS')) + dx))
        db.insert(ip + k, c)

    def fixp(o, d):
        f = o.get('PFILE')
        if f and not os.path.isabs(f):
            o.set('PFILE', os.path.relpath(os.path.normpath(os.path.join(d, f)), sdir).replace('\\', '/'))

    if os.path.normcase(bdir) != os.path.normcase(sdir):
        for o in db.findall('PAGEOBJECT'):
            fixp(o, bdir)
    kids = list(db)
    io = max(i for i, k in enumerate(kids) if k.tag == 'PAGEOBJECT') + 1
    n = 0
    for o in de.findall('PAGEOBJECT'):
        c = copy.deepcopy(o)
        c.set('OwnPage', str(int(o.get('OwnPage')) + n0))
        for at, d in (('XPOS', dx), ('gXpos', dx), ('YPOS', dy), ('gYpos', dy)):
            if c.get(at) is not None:
                c.set(at, repr(float(c.get(at)) + d))
        c.set('ItemID', str(nid)); nid += 1
        fixp(c, edir)
        db.insert(io + n, c); n += 1
    for s in db.iter('Section'):
        if s.get('To') is not None:
            s.set('To', str(n0 + len(pe) - 1))
    if db.get('ANZPAGES'):
        db.set('ANZPAGES', str(n0 + len(pe)))
    tb.write(sal, encoding='UTF-8', xml_declaration=True)
    print('paginas %d + %d = %d, objetos anexados %d -> %s' % (n0, len(pe), n0 + len(pe), n, sal))


if __name__ == '__main__':
    main()
