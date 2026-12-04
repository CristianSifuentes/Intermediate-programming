# Fuentes de las guías en PDF

Los PDF de `docs/` se generan desde estos archivos con Chrome en modo headless (sin cabecera ni pie del navegador). Si cambia el código y una guía queda desactualizada, edita la fuente y vuelve a generar el PDF.

| Fuente | PDF que genera |
|---|---|
| `guia-poo-autoshop.html` | `docs/guia-poo-autoshop.pdf` |
| `bajo-nivel/gen.py` | `docs/bajo-nivel/01-herencia.pdf` … `07-clases-abstractas.pdf` |
| `lo-que-no-haria/gen.py` | `docs/lo-que-no-haria.pdf` |

```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf=docs/guia-poo-autoshop.pdf "file://$PWD/docs/fuentes/guia-poo-autoshop.html"
python3 docs/fuentes/bajo-nivel/gen.py 01-herencia 03-encapsulamiento   # sin argumentos, las siete
python3 docs/fuentes/lo-que-no-haria/gen.py
```

Las referencias `archivo.cs:línea` de la guía general y las medidas de las guías 01 y 03 corresponden al commit `b247ec7` (develop tras la lección 36). Las guías 02 y 04 a 07 se midieron en el commit `27585df` y siguen siendo válidas: sus datos no dependen de lo que cambió después.

`lo-que-no-haria.pdf` (2.ª edición) también se comprobó en el commit `b247ec7`: cada salida «Comprobado en AutoShop» se volvió a obtener ejecutando código contra ese `AutoShop.Store`. Si cambias una regla, repite su experimento y actualiza la línea y la salida de la tarjeta, el top 5 y el plan.
