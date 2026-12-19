# TouchDesigner

## Entorno

- TouchDesigner 099.2025.33070 con Python 3.11 embebido.
- El venv del repo es `venvTD311` (`source venvTD311/bin/activate`). TD **no** tiene MediaPipe instalado; ahí está la razón de que la detección corra como proceso externo.
- YOLO entrena e infiere en GPU Apple Silicon (`device="mps"`).

### Configuración

Necesitamos nuestro propio virtual environment para poder usar las librerias que no trae por defecto TD

> Instalar Versión Python 3.11, ya que es la que utiliza TD

Crear _virtual environment_ con `python3 -m venv venvTD311`

Activarlo con `source venvTD/bin/activate`

Ya podemos instalar las librerias que necesitemos con `pip install <libreria>`

También utilizando `pip install -r requirements.txt`

## Control desde un agente (MCP)

Este repo incluye el componente `mcp_webserver_base.tox` (importado en `/project1`), que expone un **servidor API** de TouchDesigner para que agentes de IA lo controlen mediante el **Model Context Protocol (MCP)**.

- Repositorio: [github.com/8beeeaaat/touchdesigner-mcp](https://github.com/8beeeaaat/touchdesigner-mcp)
- Guía de instalación: [docs/installation.md](https://github.com/8beeeaaat/touchdesigner-mcp/blob/main/docs/installation.md)
- Última release: [releases/latest](https://github.com/8beeeaaat/touchdesigner-mcp/releases/latest)
- Versiones usadas aquí: MCP server `2.0.0` / API server `1.5.0` (compatibles entre sí)

El servidor corre en el puerto `9981` (webserverDAT `mpc_webserver`). Para que el agente se conecte, el proyecto debe estar abierto en TouchDesigner con el componente activo.

- Dentro de TD: `proyectos/mcp_webserver_base.tox` expone un WebServer DAT en el puerto **9981**.
- Lado Node: `touchdesigner-mcp-server`, versión fijada en **2.3.0** en `package.json` / `package-lock.json`.
- La configuración `opencode.json` usa `npx --no-install touchdesigner-mcp-server --stdio`: no descarga nada, usa la copia local de `node_modules`.
- `proyectos/import_modules.py` inyecta la carpeta `modules/` en `sys.path` para que los proyectos reutilicen el mismo código sin copiarlo.

## Convenciones importantes

- Los `.toe` y `.tox` son binarios comprimidos: **no editarlos como texto**. Se modifican desde TD (con el MCP), re-pegando el script dentro del componente.
- Si cambias un `.py` que está embebido en un `.toe`/`.tox`, la copia interna **no se actualiza**: hay que volver a pegarlo en TouchDesigner.
- Los proyectos de obra viven fuera del toolkit, en su propia bóveda, y referencian los `.tox` compartidos con rutas relativas (`../TD/...`). No conviene mover un `.tox` después de que un proyecto lo referencia.

### Ejemplos

#### [MediaPipe con Particulas](./proyectos/samples/mp_Particle/)

<img float="left" style="margin-right:20px" height="100" src="proyectos/samples/mp_Particle/img/out1.gif"></img>

#### [MediaPipe con Feedback](./proyectos/samples/mp_Pop/)

<img float="left" style="margin-right:20px" height="100" src="proyectos/samples/mp_Pop/pop.gif"></img>