# MyLove

Un libro-carta de 10 hojas para Laura. Se publica una hoja por día.

## Estructura

- `index.html`: la página publicada. Se genera; no se edita a mano.
- `build.py`: aquí están las hojas (lista `HOJAS`) y el código que arma `index.html`.
- `plantilla.html`: el diseño (estilos y estructura) del libro.

La página funciona sin JavaScript, así que también se ve bien en el visor de archivos del iPhone.

## Agregar una hoja

1. Agrega un bloque nuevo al final de `HOJAS` en `build.py`, con `letra`, `palabra` y `parrafos`.
2. Genera la página:

   ```bash
   python3 build.py
   ```

3. Sube los cambios:

   ```bash
   git add -A && git commit -m "Hoja N" && git push
   ```

GitHub Pages la vuelve a publicar en un par de minutos.
