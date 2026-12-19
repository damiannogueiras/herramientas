# Herramientas compartidas

Repositorio de las herramientas comunes del estudio: documentación neutral y scripts, sin modelos ni archivos de TouchDesigner.

- `docs/` — notas de TouchDesigner, Ableton, MediaPipe, OSC, Zigbee y YOLO.
- `scripts/` — captura MediaPipe (`pipe/`), detección YOLO (`yolo/`) y control Zigbee (`zigbee/`).

El checkout canónico está en `TD/herramientas/`. El repo principal de TD lo consume como submodule en esa misma ruta, y `TD/scripts` es un enlace a `herramientas/scripts` para no cambiar las rutas existentes.

Las bóvedas Obsidian lo añaden como submodule en `00-Herramientas` apuntando a `../TD/.herramientas.git`.

## Actualizar las bóvedas

```bash
cd danza                      # o rufina
git submodule update --remote 00-Herramientas
```

Para editar las notas, se hace en el repo canónico (`TD/herramientas`) y se empuja; las bóvedas deciden cuándo traer ese cambio.

## Ejecutar los scripts

Los scripts se ejecutan desde la raíz de TD con `venvTD311`, porque los modelos `.pt` viven allí y no están versionados en este repo.
