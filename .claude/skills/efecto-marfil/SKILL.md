---
name: efecto-marfil
description: Aplica a un PNG el "efecto marfil" (base marfil difuminada y borde oscuro fino) para que un icono o dibujo contraste con fondos claros tipo pergamino. Úsala cuando se pida el efecto marfil o hacer que una imagen destaque sobre el fondo claro de un documento.
---

# Efecto marfil

## Cuándo usarla
- Iconos o dibujos PNG que van a ir sobre un documento de fondo claro y variado.

## Pasos
1. Ejecuta el script de esta carpeta (en Windows `python`; en Linux/macOS `python3`):
   `python ~/.claude/skills/efecto-marfil/efecto_marfil.py "imagen.png"`
2. Admite varias imágenes o carpetas (incluye subcarpetas). Opciones:
   - `--salida RUTA`: archivo `.png` (una sola imagen) o carpeta de destino.
   - `--borde 2.2`: borde más grueso (por defecto 1.6; `0` lo quita).
   - `--quitar-fondo`: para imágenes sin transparencia con fondo **liso**.
     El contorno queda menos limpio que con un PNG transparente: avísalo.
   - `--sobrescribir`: reemplaza un resultado ya generado.
3. Si faltan dependencias: `pip install pillow numpy scipy`.
4. Mira el resultado antes de entregarlo.

## Dónde se guarda
- Por defecto, junto al original como `<nombre>_marfil.png`.
- Si el original cuelga de una carpeta `Originales`, en `editadas/` (al lado de
  `Originales`) con las mismas subcarpetas: las editadas no se mezclan con los originales.

## Receta aprobada por el usuario
Medidas para un dibujo de 475 px de lado mayor; el script las escala al tamaño real.

| Elemento | Valor |
|---|---|
| Base marfil | `#FBF4E2`, 14 px alrededor de la silueta, opacidad 95 %, desenfoque 11 |
| Relleno de huecos | Mismo marfil, opacidad 90 %, silueta cerrada con radio 26 |
| Borde | `#261610`, 1,6 px, sigue el dibujo (también los huecos) |

El lienzo crece para no cortar el difuminado (de 464×475 a unos 542×554), así que en
el documento hay que insertar la imagen algo más grande para mantener el tamaño del dibujo.

## Errores a evitar
- No sustituirlo por un halo blanco fino: sobre pergamino se quedaba corto.
- No engordar el borde: con 3,5 px al usuario le pareció demasiado.
- Nunca sobrescribir el original.

## Historial
- 2026-11-30: creación.
