# TouchDesigner

## Entorno

- TouchDesigner 099.2025.33070 con Python 3.11 embebido.
- El venv del repo es `venvTD311` (`source venvTD311/bin/activate`). TD **no** tiene MediaPipe instalado; ahí está la razón de que la detección corra como proceso externo.
- YOLO entrena e infiere en GPU Apple Silicon (`device="mps"`).

## Control desde un agente (MCP)

- Dentro de TD: `proyectos/mcp_webserver_base.tox` expone un WebServer DAT en el puerto **9981**.
- Lado Node: `touchdesigner-mcp-server`, versión fijada en **2.3.0** en `package.json` / `package-lock.json`.
- La configuración `opencode.json` usa `npx --no-install touchdesigner-mcp-server --stdio`: no descarga nada, usa la copia local de `node_modules`.
- `proyectos/import_modules.py` inyecta la carpeta `modules/` en `sys.path` para que los proyectos reutilicen el mismo código sin copiarlo.

## Convenciones importantes

- Los `.toe` y `.tox` son binarios comprimidos: **no editarlos como texto**. Se modifican desde TD (con el MCP), re-pegando el script dentro del componente.
- Si cambias un `.py` que está embebido en un `.toe`/`.tox`, la copia interna **no se actualiza**: hay que volver a pegarlo en TouchDesigner.
- Los proyectos de obra viven fuera del toolkit, en su propia bóveda, y referencian los `.tox` compartidos con rutas relativas (`../TD/...`). No conviene mover un `.tox` después de que un proyecto lo referencia.
