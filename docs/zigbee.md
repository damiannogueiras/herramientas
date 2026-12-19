# Zigbee

Control de dispositivos reales desde TouchDesigner. El código Zigbee corre como proceso independiente en `TD/scripts/zigbee/`.

## Red

- Coordinador: dongle Sonoff con chip EFR32 (`bellows` + `zigpy`).
- Canal Zigbee **15**, cluster OnOff **0x0006**.
- Config en `config.py` y `lampara.py`: puerto serie `/dev/cu.usbserial-3130` y base de datos `zigbee.db`.
- Los comandos se ejecutan desde la raíz del repo para que ambos programas usen la misma `zigbee.db`.

## Uso básico

```bash
source venvTD311/bin/activate
python scripts/zigbee/config.py pair          # abre la red 120 s para emparejar
python scripts/zigbee/config.py devices       # lista dispositivos
python scripts/zigbee/config.py on -d 0xFF47
python scripts/zigbee/lampara.py              # terminal interactiva, mantiene la conexión
```

En `lampara.py`: teclas `1` encender, `2` alternar, `0` apagar, `q` salir.

## OSC

Escucha en **7001** y responde en **7000**. Detalles completos en [[osc]] y en `scripts/zigbee/README.md`.

> `zigbee.db` contiene credenciales de la red: no versionarla ni compartirla.
