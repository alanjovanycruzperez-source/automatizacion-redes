
from telnetlib3.sync import TelnetConnection
import time

# Datos de conexion de R3
HOST = "192.168.119.128"
PORT = 5004

try:
    print("Conectando con R3...")

    with TelnetConnection(HOST, PORT, timeout=5, connect_timeout=10) as tn:

        print("Conexion Telnet establecida correctamente.")

        # Enviar Enter para activar la consola
        tn.write("\r\n")
        tn.flush()
        time.sleep(1)

        # Leer respuesta inicial
        try:
            respuesta = tn.read_some(timeout=2)
            print(respuesta)
        except TimeoutError:
            print("No se recibio mensaje inicial.")

        # Comandos de consulta para las dos redes
        comandos = [
            "enable",
            "show ip interface brief",
            "show ip route"
        ]

        # Ejecutar comandos
        for comando in comandos:
            print(f"\nEjecutando: {comando}")

            tn.write(comando + "\r\n")
            tn.flush()
            time.sleep(1)

            try:
                respuesta = tn.read_some(timeout=3)
                print(respuesta)
            except TimeoutError:
                print("No se recibio respuesta del comando.")

        print("\nConsulta de R3 finalizada correctamente.")

except Exception as e:
    print(f"Error durante la conexion: {e}")
