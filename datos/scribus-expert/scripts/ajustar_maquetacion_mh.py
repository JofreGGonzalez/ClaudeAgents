# -*- coding: utf-8 -*-
"""
Ajuste automatico de la maquetacion de las paginas-ficha MH generadas con generar_paginas_mh.py.
Se ejecuta DENTRO de Scribus 1.6.5 (sin GUI):

  & "C:\\Program Files\\Scribus 1.6.5\\Scribus.exe" -g -ns -py "...\\ajustar_maquetacion_mh.py" "<doc.sla>" [--guardar "<salida.sla>"] [--pdf "<preview.pdf>"] [--dpi 110] [--desde N]
  (--desde N: ajusta solo las paginas N..fin, p. ej. tras anexar paginas nuevas; la comprobacion final de
   desbordamientos sigue cubriendo todo el documento)
  (argumentos SIN "--" delante de la ruta del .sla)

Que hace en cada pagina (imita los retoques manuales del usuario en Gen1/Gen2):
  * Bloque superior: intro -> titulo 1 -> texto 1 -> titulo 2 -> texto 2, apilados segun la altura REAL
    del texto (busqueda binaria del alto minimo sin desbordar). Si no cabe hasta y=210,5 mm prueba
    a subir la intro y a bajar el cuerpo (12 -> 11 -> 10,5 -> 10). El espacio sobrante se reparte en los huecos.
  * Habitat: alto real del texto; iconos de habitat centrados en la columna (paso 12 mm) y en el hueco libre.
  * Comportamiento: baja el cuerpo si el texto pasa de y=269 mm.
  * Ficha lateral: si desborda se alarga (hasta 86 mm); avisa si algun valor ocupa 2 lineas.
  * Comprueba imagenes no encontradas.
Log: <sla>.ajuste.log
"""
import sys, os, traceback

PROTEGIDOS = [os.path.normcase(os.path.abspath(p)) for p in (
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen2.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4_backup_2026-11-26.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen5_Parte1.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen5_Parte2.sla")]

LIM_SUP = 209.0          # fin del texto 2 (a 210,5 la ultima linea pisa la greca inferior derecha)
LIM_COMP = 269.0         # fin del texto de Comportamiento
LIM_ICONO_Y = 258.0      # y maxima de los iconos de habitat (10 mm de alto)
HAB_CX, HAB_PASO, HAB_WH = 65.8, 12.0, 10.0
GAP_INTRO, GAP_SEC, TIT_A_TEXTO = 4.0, 3.0, 8.0
TIT_H = 7.5              # alto del marco de titulo de seccion: con 6,5 mm "Tipos" (p con descendente) desborda
GAP_MAX = 6.0            # hueco maximo al repartir el espacio sobrante


def parse_args():
    a = list(sys.argv[1:])
    if '--' in a:
        a = a[a.index('--') + 1:]
    cfg = {'sla': a.pop(0)}
    while a:
        k = a.pop(0)
        if k in ('--guardar', '--pdf', '--dpi', '--desde'):
            cfg[k[2:]] = a.pop(0)
    return cfg


def main():
    cfg = parse_args()
    import scribus as S
    log = open(cfg['sla'] + '.ajuste.log', 'w', encoding='utf-8')
    w = lambda s: (log.write(s + '\n'), log.flush())
    try:
        S.openDoc(cfg['sla'])
        S.setUnit(S.UNIT_MILLIMETERS)

        def fits(n):
            S.layoutText(n)
            return not S.textOverflows(n)

        def min_h(n, hmax):
            """alto minimo (mm, paso 0,25) para que el texto no desborde; None si ni con hmax."""
            wdt = S.getSize(n)[0]
            S.sizeObject(wdt, hmax, n)
            if not fits(n):
                return None
            lo, hi = 2.0, hmax
            while hi - lo > 0.25:
                mid = (lo + hi) / 2
                S.sizeObject(wdt, mid, n)
                if fits(n):
                    hi = mid
                else:
                    lo = mid
            S.sizeObject(wdt, hi, n)
            return hi

        def set_pt(n, pt):
            S.selectText(0, len(S.getAllText(n)), n)   # todo el texto (los ITEXT llevan su propio FONTSIZE)
            S.setFontSize(pt, n)
            S.selectText(0, 0, n)

        def move(n, x, y, h=None):
            S.moveObjectAbs(x, y, n)
            if h is not None:
                S.sizeObject(S.getSize(n)[0], h, n)

        problemas = 0
        n_pag = S.pageCount()
        w('paginas %d' % n_pag)
        desde = int(cfg.get('desde') or 1)   # --desde N: solo ajusta las paginas N..fin (las anteriores no se tocan)
        for pg in range(desde, n_pag + 1):
            S.gotoPage(pg)
            items = S.getPageItems()
            T = []   # (name, x, y, w, h)
            I = []
            for name, typ, _ in items:
                x, y = S.getPosition(name)
                ww, hh = S.getSize(name)
                (T if typ == 4 else I if typ == 2 else []).append((name, x, y, ww, hh))
                if typ == 2:
                    f = S.getImageFile(name)
                    if f and not os.path.exists(f):
                        w('p%d IMAGEN NO ENCONTRADA %s' % (pg, f)); problemas += 1
            pick = lambda c: [t for t in T if c(t)]
            intro = pick(lambda t: 95 < t[2] < 112 and t[1] < 52 and t[3] > 80)
            stit = sorted(pick(lambda t: 40 < t[1] < 46 and 120 < t[2] < 205 and t[4] < 8 and t[3] > 90), key=lambda t: t[2])
            stxt = sorted(pick(lambda t: 40 < t[1] < 46 and 125 < t[2] < 210 and t[4] >= 8 and t[3] > 90), key=lambda t: t[2])
            ficha = pick(lambda t: 149 < t[1] < 152 and 100 < t[2] < 110 and t[3] < 30)
            habt = pick(lambda t: abs(t[1] - 41.0) < 1.5 and abs(t[2] - 224.25) < 3 and abs(t[3] - 49.58) < 1)
            comp = pick(lambda t: abs(t[1] - 100.66) < 1.5 and abs(t[2] - 224.25) < 3 and abs(t[3] - 67.25) < 1)
            hicos = sorted([i for i in I if abs(i[3] - 10) < 0.6 and i[2] > 228 and i[1] < 95], key=lambda i: i[1])
            if not (intro and len(stit) == 2 and len(stxt) == 2 and ficha and habt and comp):
                w('p%d ROLES NO RECONOCIDOS intro=%d stit=%d stxt=%d ficha=%d hab=%d comp=%d'
                  % (pg, len(intro), len(stit), len(stxt), len(ficha), len(habt), len(comp)))
                problemas += 1
                continue
            nombre = S.getImageFile([i for i in I if abs(i[3] - 76.5) < 1][0][0]) if [i for i in I if abs(i[3] - 76.5) < 1] else '?'
            nombre = os.path.basename(nombre)
            it, (t1, t2), (b1, b2) = intro[0], stit, stxt
            ix, iy0 = it[1], it[2]
            verso = abs(iy0 - 106.0) > 0.5 # intro con geometria propia (verso centrado, como Fatalis): posicion fija
            # ---------- bloque superior ----------
            if verso:
                pruebas = [(None, 12, iy0), (None, 11, iy0), (None, 10.5, iy0), (None, 10, iy0)]
            else:
                pruebas = [(12, 12, 106), (12, 12, 104), (12, 11, 106), (12, 11, 104), (11, 11, 104),
                           (11, 10.5, 103), (11, 10, 102),
                           # ultimo recurso (Gaismagorm, ClaudeGen5_Parte2 p.2, 26/11/2026): intro tambien a 10,5/10
                           (10.5, 10, 102), (10.5, 10, 101), (10, 10, 101)]
            ok = None
            for ipt, bpt, y0 in pruebas:
                if ipt:
                    set_pt(it[0], ipt)
                set_pt(b1[0], bpt); set_pt(b2[0], bpt)
                hi_ = min_h(it[0], 45)
                h1 = min_h(b1[0], 70)
                h2 = min_h(b2[0], 70)
                if None in (hi_, h1, h2):
                    continue
                fin = y0 + hi_ + GAP_INTRO + TIT_A_TEXTO + h1 + GAP_SEC + TIT_A_TEXTO + h2
                if fin <= LIM_SUP:
                    ok = (ipt, bpt, y0, hi_, h1, h2, fin)
                    break
            if not ok:
                w('p%d %s NO CABE el bloque superior ni a 10 pt' % (pg, nombre)); problemas += 1
                continue
            ipt, bpt, y0, hi_, h1, h2, fin = ok
            extra = LIM_SUP - fin
            g = min(GAP_MAX, (GAP_INTRO + GAP_SEC + extra) / 2.0)   # dos huecos iguales
            gi, gs = max(GAP_INTRO, g), max(GAP_SEC, g)
            if gi + gs - GAP_INTRO - GAP_SEC > extra:
                gi, gs = GAP_INTRO, GAP_SEC
            move(it[0], ix, y0, hi_ + 1.0)
            y = y0 + hi_ + gi
            move(t1[0], t1[1], y, TIT_H); move(b1[0], b1[1], y + TIT_A_TEXTO, h1 + 1.0)
            y = y + TIT_A_TEXTO + h1 + gs
            move(t2[0], t2[1], y, TIT_H); move(b2[0], b2[1], y + TIT_A_TEXTO, h2 + 1.0)
            fin_real = y + TIT_A_TEXTO + h2
            # ---------- habitat ----------
            ht = habt[0]
            nic = len(hicos)
            hok = None
            for pt in (12, 11, 10.5, 10):
                set_pt(ht[0], pt)
                hh = min_h(ht[0], 46)
                if hh is None:
                    continue
                fin_h = ht[2] + hh
                if not nic or fin_h + 1.0 <= LIM_ICONO_Y:
                    hok = (pt, hh, fin_h)
                    break
            if not hok:
                w('p%d %s HABITAT no cabe con iconos' % (pg, nombre)); problemas += 1
                hok = (10, hh or 40, ht[2] + (hh or 40))
            hpt, hh, fin_h = hok
            S.sizeObject(ht[3], hh + 1.0, ht[0])
            if nic:
                libre_top = fin_h + 1.0
                yic = libre_top + max(0.0, (268.0 - libre_top - HAB_WH) / 2.0)
                yic = min(max(yic, libre_top), LIM_ICONO_Y)
                x0 = HAB_CX - (nic * HAB_WH + (nic - 1) * (HAB_PASO - HAB_WH)) / 2.0
                for j, ic in enumerate(hicos):
                    S.moveObjectAbs(x0 + j * HAB_PASO, yic, ic[0])
            # ---------- comportamiento ----------
            ct = comp[0]
            cok = None
            for pt in (12, 11, 10.5, 10):
                set_pt(ct[0], pt)
                ch = min_h(ct[0], 55)
                if ch is not None and ct[2] + ch <= LIM_COMP:
                    cok = (pt, ch)
                    break
            if not cok:
                w('p%d %s COMPORTAMIENTO no cabe' % (pg, nombre)); problemas += 1
                cok = (10, 46)
            S.sizeObject(ct[3], max(cok[1] + 1.0, 42.0), ct[0])
            # ---------- ficha lateral ----------
            fi = ficha[0]
            fh = fi[4]
            if not fits(fi[0]):
                fh = min_h(fi[0], 86) or 86
                fh = max(fh + 1.0, 80.0)
                S.sizeObject(fi[3], fh, fi[0])
                if not fits(fi[0]):
                    w('p%d %s FICHA LATERAL desborda' % (pg, nombre)); problemas += 1
            paras = S.getAllText(fi[0]).count('\r') + S.getAllText(fi[0]).count('\n') + 1
            lineas = S.getTextLines(fi[0])
            aviso_f = '' if lineas <= paras else '  AVISO ficha: %d lineas para %d parrafos (algun valor parte linea)' % (lineas, paras)
            if aviso_f:
                problemas += 1
            w('p%d %-34s intro %s/%.1f@%.1f  cuerpo %.1f  sup-fin %.1f | hab %.1fpt fin %.1f iconos %d | comp %.1fpt fin %.1f | ficha %.0f mm%s'
              % (pg, nombre, ipt or 'verso', hi_, y0, bpt, fin_real, hpt, fin_h, nic, cok[0], ct[2] + cok[1], fh, aviso_f))
        # comprobacion final de desbordamientos en todo el documento
        for pg in range(1, n_pag + 1):
            S.gotoPage(pg)
            for name, typ, _ in S.getPageItems():
                if typ == 4 and S.textOverflows(name):
                    w('p%d DESBORDA %s "%s"' % (pg, name, S.getAllText(name)[:40])); problemas += 1
        w('problemas pendientes: %d' % problemas)
        if cfg.get('guardar'):
            gp = os.path.abspath(cfg['guardar'])
            if os.path.normcase(gp) in PROTEGIDOS:
                w('NO se guarda: ruta protegida')
            else:
                S.saveDocAs(gp); w('guardado %s' % gp)
        if cfg.get('pdf'):
            pdf = S.PDFfile()
            pdf.file = cfg['pdf']
            dpi = int(cfg.get('dpi') or 110)
            try:
                pdf.resolution = dpi
                pdf.downsample = dpi
            except Exception as e:
                w('pdf downsample: %r' % e)
            pdf.save(); w('PDF %s' % cfg['pdf'])
        S.closeDoc()
    except Exception:
        w(traceback.format_exc())
    log.close()


main()

