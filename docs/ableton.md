# Ableton

## Dónde está

La herramienta compartida vive en `/Users/mini/Damian/Ableton/`, fuera del repo de TD:

- `ableton-mcp-extended/` — servidor MCP y sus dependencias (tiene su propio `.venv`).
- `opencode.json` — configura el MCP local:
  ```json
  "command": ["ableton-mcp-extended/.venv/bin/python", "ableton-mcp-extended/MCP_Server/server.py"]
  ```
- Los proyectos `.als` y sus sets de prueba están en esa misma carpeta (`ElViaje/`, `Projects_test/`, `testMCP Project/`).

## Cómo evitar duplicados

- Las extensiones Python y los dispositivos compartidos se guardan **una sola vez** en `Ableton/`.
- Cada proyecto referencia esa copia; no se copia la misma extensión dentro de cada carpeta de obra.
- Los códigos que se usan desde TD (por ejemplo `TDAbletonExt.py`) se cargan vía `sys.path`, no se duplican por proyecto.

## Relación con TouchDesigner

La comunicación TD ↔ Ableton se hace por OSC. La parte de TD se configura en cada `.toe` de la obra; la parte de Ableton vive en el set `.als` de esa obra. Lo reutilizable (MCP, extensiones) se queda en `Ableton/`.
