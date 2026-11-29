
from telnetlib3.sync import TelnetConnection
import time

# Datos de conexión de R1
HOST = "192.168.119.128"
PORT = 5013

try:
    print("Conectando con R1...")

    with TelnetConnection(HOST, PORT, timeout=5, connect_timeout=10) as tn:

        print("Conexión Telnet establecida correctamente.")

        # Enviar Enter para despertar la consola
        tn.write("\r\n")
        tn.flush()

        time.sleep(1)

        # Leer la respuesta inicial
        try:
            respuesta = tn.read_some(timeout=2)
            print(respuesta)
        except TimeoutError:
            print("La consola no envio mensaje inicial.")

        # Comandos que se ejecutaran en R1
        comandos = [
            "enable",
            "configure terminal",
            "hostname R1",
            "interface gigabitEthernet0/0",
            "ip address 10.0.0.1 255.255.255.252",
            "no shutdown",
            "exit",
            "end",
            "show ip interface brief"
        ]

        # Enviar comandos uno por uno
        for comando in comandos:
            print(f"\nEjecutando: {comando}")

            tn.write(comando + "\r\n")
            tn.flush()

            time.sleep(1)

            try:
                respuesta = tn.read_some(timeout=2)
                print(respuesta)
            except TimeoutError:
                print("No se recibio respuesta en este comando.")

        print("\nScript finalizado correctamente.")

except Exception as e:
    print(f"Error durante la conexion: {e}")
