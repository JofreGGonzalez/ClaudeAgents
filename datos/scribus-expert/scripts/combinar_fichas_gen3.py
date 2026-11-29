import json, os
D = r"C:\Users\jofre\Documents\MH_Fichas\Gen3"
orden = json.load(open(os.path.join(D, 'ORDEN_Gen3.json'), encoding='utf-8'))
out = []
for o in sorted(orden, key=lambda r: r['orden']):
    e = json.load(open(os.path.join(D, o['archivo']), encoding='utf-8'))[0]
    if e['nombre'] == 'Lagiacrus del Abismo':
        # intro en verso centrada, como Fatalis (Gen1 p.28)
        e['maquetacion'] = {'intro': {'x': 46.0, 'y': 104.5, 'w': 92.0, 'h': 39.0, 'align': '1', 'pt': '11'}}
    if e['ficha'].get('clase') == 'Wyvern de colmillos':
        e['ficha']['clase'] = 'Wyvern de\ncolmillos'   # no cabe en una linea de la ficha lateral
    out.append(e)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'datos_Gen3.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out))

