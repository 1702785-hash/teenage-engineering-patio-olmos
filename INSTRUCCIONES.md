# Teenage Engineering · Edición y publicación

Web del proyecto en [Cloudflare Pages](https://teenageengineering.pages.dev/).

## Vista previa

Desde la raíz del repositorio, ejecutá:

```powershell
python -m http.server 8791 --bind 127.0.0.1 --directory site
```

- [Presentación](http://127.0.0.1:8791/?modo=presentacion). Usá scroll, flechas, Page Up y Page Down. Inicio y Fin saltan a los extremos. El botón ⛶ activa la pantalla completa si el navegador la admite. El avance es manual.
- [Exploración](http://127.0.0.1:8791/?modo=exploracion). El índice lleva a cada sección. Tocá o hacé clic en una imagen para ampliarla.
- El QR del cierre lleva a la URL pública de exploración. El QR impreso anterior lleva a la raíz, que también abre ese modo.

## Editar escenas

El contenido de las siete escenas está en `site/scenes.js`. Los recursos se guardan en `site/assets/`. El resto de la web se construye a partir de ese archivo.

- `media` contiene los visuales principales compartidos por ambos modos. `extra` contiene la galería complementaria de exploración.
- Cada visual se escribe como `['archivo.webp', 'Epígrafe descriptivo']`. Para completar un recurso pendiente, reemplazá el `null` por el nombre del archivo.
- WebP y JPG funcionan para imágenes. MP4 y WebM aparecen con controles de reproducción, en silencio y en bucle. Mantené cada archivo por debajo de 25 MB y evitá espacios en los nombres nuevos.
- `copy` contiene la memoria de exploración. `links` permite enlazar documentación PDF. Si actualizás los planos o la lámina en el repositorio, actualizá también las copias publicables de `site/assets/`.

## Publicar desde main

Revisá ambas vistas por HTTP. Con `main` actualizado y los cambios aprobados, ejecutá:

```powershell
powershell -ExecutionPolicy Bypass -File .\publicar.ps1
```

El script sube `site/` al proyecto Cloudflare Pages `teenageengineering`. Si Cloudflare pide iniciar sesión, usá `npx.cmd wrangler@4 login`.
