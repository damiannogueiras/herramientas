# Protocolo OSC

Todos los productores usan `127.0.0.1`. Hay dos puertos con sentidos distintos.

## Puertos

| Puerto | Dirección | Quién lo usa |
|---|---|---|
| **7000** | productores → TouchDesigner | `pipe_*.py`, `yolo_*.py`, `lampara.py` |
| **7001** | TouchDesigner → `lampara.py` | OSC Out del proyecto |

`lampara.py` es la excepción: escucha en 7001 y responde en 7000. Por eso TD tiene un OSC In en 7000 y un OSC Out en 7001.

## Rutas de MediaPipe

| Ruta | Valor |
|---|---|
| `/pose/landmarks` | 99 floats (33 landmarks × x,y,z) |
| `/pose/estado` | `SIN_PERSONA` / `DE_PIE` / `INCLINADO` / `OTRA` |
| `/pose/mano_derecha_estirada` | `1.0` / `0.0` |
| `/mano/{left\|right}/grasper` | apertura `0..1` |
| `/mano/{left\|right}/indice` | `[x, y]` |

## Rutas de YOLO

| Ruta | Valor |
|---|---|
| `/objeto/{clase}/centro` | `[x_norm, y_norm]` |
| `/objeto/{clase}/coordenadas` | `[x_norm, y_norm, confianza]` |

## Rutas de Zigbee

| Sentido | Ruta | Valor |
|---|---|---|
| TD → script (7001) | `/lampara` | cadena `a` / `s` / `d` |
| TD → script (7001) | `/lampara/ka` · `/lampara/ks` · `/lampara/kd` | `1` (el `0` se ignora) |
| script → TD (7000) | `/lampara` | `1` / `2` / `0` (tecla local) |
| script → TD (7000) | `/lampara/estado` | `1` / `0` (estado real) |

> Regla: los mensajes de **notificación** que el script devuelve a TD no se reenvían al mismo handler de comandos.
