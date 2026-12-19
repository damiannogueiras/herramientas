# YOLO

Detección de figuras planas sobre la mesa, con dos modelos distintos.

## Modelo entrenado

- Script: `TD/scripts/yolo/yolo_aviador.py`.
- Pesos: `TD/runs/segment/train-3obj/weights/best.pt`.
- Clases: `aviador`, `van`, `moon`.
- Usa `model.track()` con `persist=True` y mantiene la última posición durante 30 frames si pierde el objeto.
- Envía `/objeto/{clase}/centro` → `[x_norm, y_norm]`.

## Modelo zero-shot

- Script: `TD/scripts/yolo/yolo_test.py`.
- Pesos base: `TD/yoloe-26s-seg.pt` (no requiere entrenamiento).
- Limita la detección con `model.set_classes([...])` (por defecto `cup`).
- Inferencia con escala 2× e `imgsz=1920` para objetos pequeños.
- Envía `/objeto/{clase}/coordenadas` → `[x_norm, y_norm, confianza]`.

## Entorno y rutas

- Ambos corren en `venvTD311` con `device="mps"`.
- `BASE_DIR` se resuelve desde la raíz del repo (los scripts están en `scripts/yolo/`).
- Los `.pt` de la raíz (`yoloe-26s-seg.pt`, `yolov8n-seg.pt`, `yolov8s-seg.pt`) son pesos iniciales, no modelos entrenados.
- El dataset y el script de entrenamiento están en `TD/train/`; el detalle del proceso está en `train/README.md`.

> Cámara 0–3, salida con `q`, OSC a `127.0.0.1:7000`.
