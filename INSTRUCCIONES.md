# Teenage Engineering: cómo editar y volver a publicar

Web: https://teenageengineering.pages.dev/ (Cloudflare Pages, proyecto `teenageengineering`)

## Archivos
- `site/`: lo único que se publica.
  - `site/index.html`: textos, estilos y estructura.
  - `site/assets/`: imágenes.
- `qr-teenageengineering.png`: QR para imprimir.
- `publicar.ps1`: publica una nueva versión.

## Cambiar contenido
- **Texto:** abrir `index.html` con un editor (VS Code, Bloc de notas), cambiarlo y guardar en UTF-8.
- **Reemplazar una imagen:** copiar la nueva en `assets/` con el mismo nombre. Recomendado: WebP o JPG, hasta 2000 px de ancho.
- **Agregar una imagen** (planta, corte, detalle): dentro de `<div class="gallery">`, copiar un bloque `<figure>...</figure>` y cambiar la ruta (en `data-full` y en `src`), el `alt` y el epígrafe.
- **Agregar un video:** subirlo a YouTube o Vimeo e insertar su código `<iframe>`. Cloudflare Pages no admite archivos de más de 25 MB.
- Los nombres de archivo distinguen mayúsculas; evitar espacios y acentos.

`assets/layout.webp` (planta) está publicado, pero la página todavía no lo muestra.

## Publicar
1. Abrir `site/index.html` en el navegador y revisar.
2. En PowerShell, dentro de esta carpeta:

       powershell -ExecutionPolicy Bypass -File .\publicar.ps1

3. Si pide iniciar sesión: `npx wrangler@4 login`.

Alternativa sin comandos: panel de Cloudflare > Workers & Pages > `teenageengineering` > Create deployment > subir la carpeta `site`.

La dirección y el QR no cambian al publicar nuevas versiones.
