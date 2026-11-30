#!/usr/bin/env python3
"""Efecto marfil: base marfil difuminada + borde oscuro fino para iconos PNG.

Uso:
  python efecto_marfil.py imagen.png [mas.png | carpeta ...] [--salida RUTA]
                          [--borde 1.6] [--quitar-fondo] [--sobrescribir]

Requiere: pillow, numpy, scipy.
"""
import argparse
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image, ImageFilter, ImageOps
    from scipy import ndimage as nd
except ImportError as e:
    sys.exit(f"Falta una dependencia ({e.name}). Instala: pip install pillow numpy scipy")

# Medidas en px para un dibujo cuyo lado mayor mide REF px; se escalan al tamaño real.
REF = 475
MARGEN = 56          # lienzo extra para que el difuminado no se corte
CIERRE = 26          # radio para unir separaciones y detectar la silueta
BASE = 14            # extensión sólida de la base marfil fuera de la silueta
DIFUMINADO = 11      # desenfoque gaussiano de la base
BORDE = 1.6          # grosor del borde oscuro
MARFIL = (251, 244, 226)
TINTA = (38, 22, 16)
OPACIDAD_BASE = 0.95
OPACIDAD_RELLENO = 0.90
MAX_LADO_SUPER = 4800   # límite del lienzo supermuestreado (memoria)
SUFIJO = "_marfil"


class SinTransparencia(Exception):
    pass


def quitar_fondo_liso(im, tolerancia=28):
    """Hace transparente el fondo de color uniforme conectado con los bordes."""
    arr = np.array(im)
    rgb = arr[..., :3].astype(np.int16)
    marco = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    color = np.median(marco, axis=0)
    if (np.abs(marco - color).max(axis=1) <= tolerancia).mean() < 0.9:
        raise SinTransparencia("el fondo no es de un color uniforme; hay que recortarlo antes")
    parecido = np.abs(rgb - color).max(axis=2) <= tolerancia
    etiquetas, _ = nd.label(parecido)
    borde = np.unique(np.concatenate(
        [etiquetas[0], etiquetas[-1], etiquetas[:, 0], etiquetas[:, -1]]))
    arr[np.isin(etiquetas, borde[borde != 0]), 3] = 0
    return Image.fromarray(arr)


def aplicar_efecto(im, borde=BORDE, quitar_fondo=False):
    im = im.convert("RGBA")
    if np.array(im.getchannel("A")).min() > 250:
        if not quitar_fondo:
            raise SinTransparencia("no tiene fondo transparente (usa --quitar-fondo si es liso)")
        im = quitar_fondo_liso(im)
    caja = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if caja is None:
        raise ValueError("la imagen está vacía (totalmente transparente)")
    src = im.crop(caja)
    f = max(src.size) / REF
    p = int(np.ceil(MARGEN * f)) + 2
    lienzo = Image.new("RGBA", (src.width + 2 * p, src.height + 2 * p), (0, 0, 0, 0))
    lienzo.paste(src, (p, p))
    w, h = lienzo.size
    s = max(1, min(8, MAX_LADO_SUPER // max(w, h)))

    alfa = np.array(lienzo.getchannel("A").resize((w * s, h * s), Image.BICUBIC)) >= 128
    if not alfa.any():
        raise ValueError("la imagen no tiene ninguna zona suficientemente opaca")

    def distancia_fuera(m):
        return nd.distance_transform_edt(~m) / s

    d_alfa = distancia_fuera(alfa)
    radio = CIERRE * f
    dilatada = d_alfa <= radio
    cerrada = (nd.distance_transform_edt(dilatada) / s > radio) | alfa
    silueta = nd.binary_fill_holes(cerrada)
    d_silueta = distancia_fuera(silueta)

    def capa(mascara, color, opacidad=1.0, desenfoque=0.0):
        k = Image.fromarray(mascara.astype(np.uint8) * 255).resize((w, h), Image.BOX)
        if desenfoque:
            k = k.filter(ImageFilter.GaussianBlur(desenfoque))
        c = Image.new("RGBA", (w, h), color + (0,))
        c.putalpha(k.point(lambda v: round(v * opacidad)))
        return c

    res = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    res.alpha_composite(capa(d_silueta <= BASE * f, MARFIL, OPACIDAD_BASE, DIFUMINADO * f))
    res.alpha_composite(capa(silueta, MARFIL, OPACIDAD_RELLENO, 1.0 * f))
    if borde > 0:
        res.alpha_composite(capa(d_alfa <= borde * f, TINTA))
    res.alpha_composite(lienzo)
    return res.crop(res.getchannel("A").point(lambda v: 255 if v > 1 else 0).getbbox())


def ruta_salida(entrada, salida, varias):
    nombre = f"{entrada.stem}{SUFIJO}.png"
    if salida:
        if salida.suffix.lower() == ".png" and not varias:
            return salida
        return salida / nombre
    # Si cuelga de una carpeta "Originales", guarda en "editadas" (al lado) con las mismas subcarpetas.
    absoluta = entrada.resolve()
    for carpeta in absoluta.parents:
        if carpeta.name.lower() == "originales":
            return carpeta.parent / "editadas" / absoluta.parent.relative_to(carpeta) / nombre
    return entrada.with_name(nombre)


def reunir(rutas):
    for r in rutas:
        if r.is_dir():
            yield from sorted(
                x for x in r.rglob("*")
                if x.suffix.lower() == ".png" and not x.stem.endswith(SUFIJO))
        else:
            yield r


def main():
    ap = argparse.ArgumentParser(description="Aplica el efecto marfil a imágenes PNG.")
    ap.add_argument("entradas", nargs="+", type=Path, help="imágenes o carpetas")
    ap.add_argument("--salida", type=Path, help="archivo .png (una sola imagen) o carpeta")
    ap.add_argument("--borde", type=float, default=BORDE, help="grosor del borde (def. %(default)s; 0 = sin borde)")
    ap.add_argument("--quitar-fondo", action="store_true", help="elimina un fondo liso antes de aplicar el efecto")
    ap.add_argument("--sobrescribir", action="store_true", help="reemplaza resultados que ya existan")
    a = ap.parse_args()

    imagenes = list(reunir(a.entradas))
    if not imagenes:
        sys.exit("No se ha encontrado ninguna imagen PNG.")
    varias = len(imagenes) > 1 or any(r.is_dir() for r in a.entradas)
    errores = 0
    usadas = set()
    for entrada in imagenes:
        try:
            destino = ruta_salida(entrada, a.salida, varias)
            if destino.resolve() == entrada.resolve():
                raise ValueError("la salida coincide con el original; no se sobrescribe")
            if destino.resolve() in usadas:
                raise ValueError(f"otra imagen de esta tanda ya se ha guardado en {destino}")
            if destino.exists() and not a.sobrescribir:
                raise ValueError(f"ya existe {destino} (usa --sobrescribir)")
            with Image.open(entrada) as original:
                dpi = original.info.get("dpi")
                res = aplicar_efecto(ImageOps.exif_transpose(original), a.borde, a.quitar_fondo)
            destino.parent.mkdir(parents=True, exist_ok=True)
            res.save(destino, "PNG", **({"dpi": dpi} if dpi else {}))
            usadas.add(destino.resolve())
            print(f"OK    {entrada} -> {destino} ({res.width}x{res.height})")
        except (OSError, ValueError, SinTransparencia) as e:
            errores += 1
            print(f"ERROR {entrada}: {e}", file=sys.stderr)
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
