# Teenage Engineering · Edición y publicación

Web del proyecto en [Cloudflare Pages](https://teenageengineering.pages.dev/).

## Vista previa

Desde la raíz del repositorio, ejecutá:

```powershell
python -m http.server 8791 --bind 127.0.0.1 --directory site
```

Abrí la [landing local](http://127.0.0.1:8791/). El índice enlaza a las secciones y las imágenes se pueden ampliar. Los clips integrados tienen controles y se reproducen sin audio al entrar en pantalla, según la preferencia de movimiento del navegador.

## Editar el contenido

- `site/scenes.js` reúne las secciones, los medios y los enlaces a la documentación.
- Cada medio usa `[archivo, epígrafe]`. Agregá un tercer valor para el póster de un video o el GIF alternativo de una imagen fija.
- Guardá los recursos en `site/assets/` y mantené cada archivo por debajo de 25 MB. Usá MP4 H.264 a 1080p y sin audio para los clips.
- Usá renders o videos del diseño vigente para mostrar el espacio. Para planos, cortes y axonométricas, conservá la documentación técnica completa.
- Si actualizás los planos o la lámina, actualizá también las copias publicables de `site/assets/`.

## Publicar en Cloudflare

Revisá la landing por HTTP. Para publicar el contenido aprobado de `web-presentacion` desde otra PC, actualizá esa rama y ejecutá:

```powershell
git fetch origin
git switch web-presentacion
git pull --ff-only
powershell -ExecutionPolicy Bypass -File .\publicar.ps1
```

El script sube `site/` al proyecto Cloudflare Pages `teenageengineering`. Si Cloudflare pide iniciar sesión, usá `npx.cmd wrangler@4 login`.
