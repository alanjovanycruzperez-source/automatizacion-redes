
import json
from pathlib import Path


def cargar_dispositivos(ruta):
    """Lee y devuelve la información del archivo JSON."""

    ruta = Path(ruta)

    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def buscar_dispositivo(dispositivos, identificador):
    """Busca un dispositivo por su ID."""

    for dispositivo in dispositivos:
        if dispositivo["id"] == identificador:
            return dispositivo

    return None


def validar_dispositivo(dispositivo):
    """Comprueba que el dispositivo tenga todos sus datos válidos."""

    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:

        # Comprueba que exista el campo
        if campo not in dispositivo:
            return False

        # Comprueba que el dato sea texto
        if not isinstance(dispositivo[campo], str):
            return False

        # Comprueba que el campo no esté vacío
        if not dispositivo[campo].strip():
            return False

    return True
