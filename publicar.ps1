# Publica la carpeta "site" en Cloudflare Pages (produccion).
python "$PSScriptRoot/herramientas/verificar_visor.py"; if ($LASTEXITCODE -ne 0) { exit 1 }
npx.cmd --yes wrangler@4 pages deploy "$PSScriptRoot\site" --project-name teenageengineering --branch main
