# Publica la carpeta "site" en Cloudflare Pages (produccion).
npx --yes wrangler@4 pages deploy "$PSScriptRoot\site" --project-name teenageengineering --branch main
