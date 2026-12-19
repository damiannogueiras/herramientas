# MediaPipe

## Dónde corre

La detección se ejecuta **fuera de TouchDesigner**, en `venvTD311`, porque TD no tiene MediaPipe.

Scripts en `TD/scripts/pipe/`:

| Script | Qué detecta | Rutas OSC que envía |
|---|---|---|
| `pipe_pose.py` | 33 landmarks del cuerpo y clasificación de postura | `/pose/landmarks`, `/pose/estado`, `/pose/mano_derecha_estirada` |
| `pipe_hand.py` | punta del índice | `/mano/{left\|right}/indice` |
| `pipe_deteccion.py` | apertura de la mano (grasper) | `/mano/{left\|right}/grasper` |

Arranque típico:

```bash
cd TD
source venvTD311/bin/activate
python scripts/pipe/pipe_pose.py
```

## Convenciones

- Prueban cámaras en los índices 0–3 y salen si no hay ninguna.
- No tienen argumentos de línea de comandos ni `if __name__ == "__main__"`: **importarlos dispara la cámara y el bucle**.
- Salen con `q`.
- Envían siempre a `127.0.0.1:7000`.

## Postura

`pipe_pose.py` clasifica en `SIN_PERSONA | DE_PIE | INCLINADO | OTRA` y calcula si la mano derecha está estirada. El plano `PLANNING.md` del repo describe la siguiente fase (landmarks normalizados y clasificación KNN).

> Los scripts son compartidos. Cada obra decide en su propio `.toe` qué hacer con estos mensajes; no se modifica el detector por obra.
