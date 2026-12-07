
import json
import tempfile
import unittest
from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    def setUp(self):
        """Prepara los dispositivos de las dos topologías."""

        self.dispositivos = [
            {
                "id": 1,
                "nombre": "PC1",
                "tipo": "Computadora",
                "ip": "10.1.1.1",
                "estado": "Configurado",
                "topologia": "Topologia 1"
            },
            {
                "id": 2,
                "nombre": "PC2",
                "tipo": "Computadora",
                "ip": "10.1.1.2",
                "estado": "Configurado",
                "topologia": "Topologia 1"
            },
            {
                "id": 3,
                "nombre": "R1-GigabitEthernet0/0",
                "tipo": "Router",
                "ip": "10.1.1.1",
                "estado": "Configurado",
                "topologia": "Topologia 2"
            },
            {
                "id": 4,
                "nombre": "R1-Loopback0",
                "tipo": "Router",
                "ip": "1.1.1.1",
                "estado": "Configurado",
                "topologia": "Topologia 2"
            },
            {
                "id": 5,
                "nombre": "R2-GigabitEthernet0/0",
                "tipo": "Router",
                "ip": "10.1.1.2",
                "estado": "Configurado",
                "topologia": "Topologia 2"
            },
            {
                "id": 6,
                "nombre": "R2-Loopback0",
                "tipo": "Router",
                "ip": "2.2.2.2",
                "estado": "Configurado",
                "topologia": "Topologia 2"
            },
            {
                "id": 7,
                "nombre": "S1-VLAN1",
                "tipo": "Switch",
                "ip": "10.1.1.3",
                "estado": "Configurado",
                "topologia": "Topologia 2"
            }
        ]

    # PRUEBA 1: Buscar un dispositivo existente
    def test_buscar_dispositivo_existente(self):

        resultado = buscar_dispositivo(
            self.dispositivos, 3
        )

        self.assertIsNotNone(resultado)
        self.assertEqual(
            resultado["nombre"],
            "R1-GigabitEthernet0/0"
        )

    # PRUEBA 2: Buscar un dispositivo inexistente
    def test_buscar_dispositivo_inexistente(self):

        resultado = buscar_dispositivo(
            self.dispositivos, 99
        )

        self.assertIsNone(resultado)

    # PRUEBA 3: Validar un dispositivo correcto
    def test_validar_dispositivo_correcto(self):

        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "10.1.1.3",
            "estado": "Configurado"
        }

        self.assertTrue(
            validar_dispositivo(dispositivo)
        )

    # PRUEBA 4: Validar un dispositivo incompleto
    def test_validar_dispositivo_incompleto(self):

        dispositivo = {
            "nombre": "Router-R3",
            "tipo": "Router",
            "ip": "10.1.1.3"
        }

        self.assertFalse(
            validar_dispositivo(dispositivo)
        )

    # PRUEBA 5: Cargar dispositivos desde JSON
    def test_cargar_dispositivos(self):

        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"

            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(
                    self.dispositivos,
                    archivo
                )

            resultado = cargar_dispositivos(ruta)

            self.assertEqual(
                len(resultado), 7
            )

            self.assertEqual(
                resultado[0]["nombre"], "PC1"
            )


if __name__ == "__main__":
    unittest.main()
