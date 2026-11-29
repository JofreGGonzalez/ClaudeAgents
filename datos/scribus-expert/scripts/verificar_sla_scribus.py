# -*- coding: utf-8 -*-
"""
Verificacion / ajuste / exportacion de un .sla DENTRO de Scribus 1.6.5 (Scripter).

Ejecucion sin GUI (probado en este equipo, Scribus termina solo al acabar el script):
  & "C:\\Program Files\\Scribus 1.6.5\\Scribus.exe" -g -ns -py "C:\\Users\\jofre\\.claude\\scribus-expert\\scripts\\verificar_sla_scribus.py" "C:\\ruta\\doc.sla" [opciones]

  (argumentos SIN "--": en 1.6.5 con "--" el script no se ejecuta. Alternativa: crea un JSON junto a este script llamado
   verificar_sla_scribus.json con {"sla": "...", "pdf": "...", "ajustar": true, ...})

Opciones:
  --pdf RUTA        exporta el documento a PDF (respeta la configuracion PDF guardada en el .sla)
  --paginas 1,2     paginas (1-based) a exportar (por defecto todas)
  --ajustar         si un marco de texto de cuerpo desborda, reduce el cuerpo 12 -> 11 -> 10.5 -> 10
  --guardar RUTA    guarda el documento (obligatorio si --ajustar quiere conservar cambios)
  --log RUTA        fichero de log (por defecto <sla>.verificacion.log)

NUNCA guarda sobre los originales protegidos.
"""
import sys, os, json, traceback

PROTEGIDOS = [os.path.normcase(os.path.abspath(p)) for p in (
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen1.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen2.sla",
    r"C:\Users\jofre\Desktop\MonsterHunterScribus Gen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen3.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4.sla",
    r"C:\Users\jofre\Desktop\ClaudeGen4_backup_2026-11-26.sla")]
PASOS_CUERPO = [11.0, 10.5, 10.0]


def parse_args():
    args = list(sys.argv[1:])
    if '--' in args:
        args = args[args.index('--') + 1:]
    cfg = {}
    if not args:
        here = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
        j = os.path.join(here, 'verificar_sla_scribus.json')
        if os.path.exists(j):
            cfg = json.load(open(j, encoding='utf-8'))
        return cfg
    cfg['sla'] = args.pop(0)
    while args:
        a = args.pop(0)
        if a == '--pdf':
            cfg['pdf'] = args.pop(0)
        elif a == '--paginas':
            cfg['paginas'] = [int(x) for x in args.pop(0).split(',')]
        elif a == '--ajustar':
            cfg['ajustar'] = True
        elif a == '--guardar':
            cfg['guardar'] = args.pop(0)
        elif a == '--log':
            cfg['log'] = args.pop(0)
    return cfg


def main():
    cfg = parse_args()
    sla = cfg.get('sla')
    logp = cfg.get('log') or ((sla + '.verificacion.log') if sla else os.path.join(os.getcwd(), 'verificar.log'))
    log = open(logp, 'w', encoding='utf-8')
    w = lambda s: (log.write(s + '\n'), log.flush())
    try:
        import scribus
        w('cfg %r' % cfg)
        scribus.openDoc(sla)
        scribus.setUnit(scribus.UNIT_MILLIMETERS)
        n = scribus.pageCount()
        w('paginas %d' % n)
        problemas = 0
        for pg in range(1, n + 1):
            scribus.gotoPage(pg)
            for name, typ, _ in scribus.getPageItems():
                if typ == 4:
                    ov = scribus.textOverflows(name)
                    if ov:
                        size = scribus.getFontSize(name)
                        x, y = scribus.getPosition(name)
                        txt = scribus.getAllText(name)[:40].replace('\n', ' | ')
                        es_ficha = x > 145 and scribus.getSize(name)[0] < 30   # ficha lateral: no se reduce (descuadraria los iconos)
                        if cfg.get('ajustar') and not es_ficha and size >= 10.5 and scribus.getFont(name) in ('Coronet Regular', 'Blackadder ITC Regular'):
                            for s in PASOS_CUERPO:
                                if s >= size:
                                    continue
                                scribus.setFontSize(s, name)
                                scribus.layoutText(name)
                                if not scribus.textOverflows(name):
                                    break
                            ov2 = scribus.textOverflows(name)
                            w('p%d %s (%.1f,%.1f) DESBORDA a %.1fpt -> ajustado a %.1fpt, desborda=%s  "%s"'
                              % (pg, name, x, y, size, scribus.getFontSize(name), bool(ov2), txt))
                            problemas += 1 if ov2 else 0
                        else:
                            w('p%d %s (%.1f,%.1f) DESBORDA (%.1fpt) "%s"' % (pg, name, x, y, size, txt))
                            problemas += 1
                elif typ == 2:
                    f = scribus.getImageFile(name)
                    if f and not os.path.exists(f):
                        w('p%d %s IMAGEN NO ENCONTRADA %s' % (pg, name, f))
                        problemas += 1
            # solape texto de habitat / iconos de habitat (los marcos no tienen contorneo de texto)
            items = scribus.getPageItems()
            hab = [n_ for n_, t_, _ in items if t_ == 4 and abs(scribus.getPosition(n_)[0] - 41.0) < 2
                   and abs(scribus.getPosition(n_)[1] - 224.2) < 3 and abs(scribus.getSize(n_)[0] - 49.6) < 1]
            icos = [n_ for n_, t_, _ in items if t_ == 2 and abs(scribus.getSize(n_)[0] - 10) < 0.5
                    and scribus.getPosition(n_)[1] > 230 and scribus.getPosition(n_)[0] < 95]
            if hab and icos:
                hx, hy = scribus.getPosition(hab[0])
                lineas = scribus.getTextLines(hab[0])
                t_ = scribus.getAllText(hab[0])
                if t_ != t_.rstrip() and lineas > 1:
                    lineas -= 1                                     # espacios finales justificados = linea en blanco
                cuerpo = scribus.getFontSize(hab[0])
                paso = 5.72 * cuerpo / 12.0                         # paso medido: 5,72 mm a 12 pt
                fondo = hy + (lineas - 1) * paso + 0.85 * paso      # base aprox. de la ultima linea
                top = min(scribus.getPosition(i)[1] for i in icos)
                if fondo > top - 0.5:
                    if cfg.get('ajustar') and fondo + 1.0 <= 257.5:
                        dy = fondo + 1.0 - top
                        for i in icos:
                            ix, iy = scribus.getPosition(i)
                            scribus.moveObjectAbs(ix, iy + dy, i)
                        w('p%d iconos de habitat bajados %.1f mm (texto de %d lineas acaba en %.1f)' % (pg, dy, lineas, fondo))
                    else:
                        w('p%d SOLAPE texto de habitat (acaba ~%.1f mm) con iconos (empiezan %.1f mm)' % (pg, fondo, top))
                        problemas += 1
        w('problemas pendientes: %d' % problemas)
        if cfg.get('guardar'):
            g = os.path.abspath(cfg['guardar'])
            if os.path.normcase(g) in PROTEGIDOS:
                w('NO se guarda: ruta protegida %s' % g)
            else:
                scribus.saveDocAs(g)
                w('guardado %s' % g)
        if cfg.get('pdf'):
            pdf = scribus.PDFfile()
            pdf.file = cfg['pdf']
            if cfg.get('paginas'):
                pdf.pages = cfg['paginas']
            pdf.save()
            w('PDF exportado %s' % cfg['pdf'])
        scribus.closeDoc()
    except Exception:
        w(traceback.format_exc())
    log.close()


main()
