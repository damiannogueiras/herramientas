"""Valores compartidos por los procesos Zigbee del proyecto."""

import os
from pathlib import Path

from dotenv import load_dotenv, set_key


ARCHIVO_ENV = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=ARCHIVO_ENV)

PUERTO = os.environ.get("ZIGBEE_PUERTO", "/dev/cu.usbserial-211130")
BASE_DATOS = "zigbee.db"
CANAL = 15
CLUSTER_ONOFF = 0x0006


def guardar_puerto(puerto):
    """Guarda el puerto descubierto en el archivo .env local."""
    guardado, _, _ = set_key(ARCHIVO_ENV, "ZIGBEE_PUERTO", puerto)
    if not guardado:
        raise OSError(f"No se pudo guardar el puerto en {ARCHIVO_ENV}.")
