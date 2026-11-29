
import asyncio
import telnetlib3

HOST = "192.168.119.128"
PUERTO = 5012

async def enviar_comando(writer, comando):
    print(f"\nEjecutando: {comando}")
    writer.write(comando + "\r\n")
    await writer.drain()
    await asyncio.sleep(1)

async def automatizar():
    try:
        print("Conectando con el router R2...")

        reader, writer = await telnetlib3.open_connection(
            host=HOST,
            port=PUERTO,
            encoding="utf8"
        )

        await asyncio.sleep(1)
        writer.write("\r\n")
        await writer.drain()
        await asyncio.sleep(1)

        # Limpiar respuesta inicial
        try:
            await asyncio.wait_for(reader.read(4096), timeout=1)
        except asyncio.TimeoutError:
            pass

        print("\nConexion establecida con R2.")

        comandos = [
            "enable",
            "configure terminal",
            "access-list 1 permit 192.168.10.0 0.0.0.255",
            "interface gigabitEthernet 0/0",
            "ip nat inside",
            "exit",
            "interface gigabitEthernet 0/1",
            "ip nat outside",
            "exit",
            "ip nat inside source list 1 interface gigabitEthernet 0/1 overload",
            "end",
            "show ip interface brief",
            "show ip nat statistics",
            "show ip nat translations"
        ]

        for comando in comandos:
            await enviar_comando(writer, comando)

        # Mostrar resultados recibidos
        await asyncio.sleep(2)

        try:
            respuesta = await asyncio.wait_for(
                reader.read(12000),
                timeout=5
            )
            print("\n===== RESULTADOS DE R2 =====")
            print(respuesta)

        except asyncio.TimeoutError:
            print("No se recibieron mas datos.")

        writer.close()
        await writer.wait_closed()

        print("\nAutomatizacion finalizada.")

    except Exception as error:
        print("Error:", error)

asyncio.run(automatizar())
