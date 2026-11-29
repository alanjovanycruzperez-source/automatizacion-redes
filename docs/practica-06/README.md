# Práctica 6: Más scripts en Python para la automatización de redes

## Objetivo

Configurar y ejecutar scripts en Python para automatizar tareas de configuración y consulta de dispositivos de red mediante Telnet, utilizando las topologías creadas en GNS3. Con esta práctica se busca aprender a establecer conexiones con los routers, enviar comandos desde Python y obtener información sobre la configuración y el funcionamiento de los dispositivos de red.

## Topologías desarrolladas

Durante la práctica se trabajó con tres topologías diferentes en GNS3:

- **Topología 1: Comunicación entre dos routers.** Se conectaron dos routers para comprobar su comunicación, configurar sus interfaces y consultar información de su estado.
- **Topología 2: Red LAN.** Se trabajó con una red local compuesta por dispositivos de red, con el propósito de configurar y comprobar la comunicación dentro de la LAN.
- **Topología 3: Interconexión de dos redes.** Se configuró un router conectado a dos redes LAN diferentes, cada una con su respectivo switch y equipo final, permitiendo la comunicación entre ambas redes.

## Scripts desarrollados

Se trabajó con scripts independientes en Python para cada una de las topologías, con la finalidad de automatizar tareas de configuración y consulta de los routers mediante conexiones Telnet.

Los scripts se organizaron dentro de la carpeta `src/practica_06/`, de la siguiente manera:

- `topologia_1_routers.py`: destinado a la comunicación y consulta de dos routers.
- `topologia_2_lan.py`: destinado a realizar operaciones relacionadas con la configuración y consulta de una red LAN.
- `topologia_3_dos_redes.py`: destinado a consultar la configuración de interfaces y la tabla de enrutamiento del router que conecta dos redes.

Mediante estos scripts se buscó reducir la necesidad de ingresar manualmente los comandos en la consola de cada router y comenzar a realizar estas tareas desde Python.

## Procedimiento

### Topología 1: Comunicación entre dos routers

Primero se construyó la topología en GNS3, conectando dos routers entre sí. Posteriormente, se configuraron sus nombres e interfaces, asignando direcciones IP compatibles con la misma red de enlace para permitir la comunicación.

Se realizaron pruebas de conectividad mediante comandos ping, con los cuales se comprobó que ambos routers podían comunicarse. También se verificó que el puerto Telnet del router fuera accesible desde la computadora, utilizando PowerShell para probar la conexión.

Después, se trabajó en el script de Python para establecer una conexión Telnet y enviar comandos al router. Durante este proceso se realizaron ajustes al código para poder recibir correctamente las respuestas del dispositivo.

### Topología 2: Red LAN

Se construyó la red LAN en GNS3, conectando los dispositivos correspondientes y realizando la configuración necesaria para que existiera comunicación dentro de la red.

Se buscó comprobar el funcionamiento de las interfaces y la conectividad entre los dispositivos, además de utilizar Python para automatizar consultas relacionadas con la configuración de la red.

### Topología 3: Interconexión de dos redes

Se construyó una topología con un router, dos switches y dos computadoras, donde cada computadora pertenecía a una red LAN diferente.

Se configuraron las interfaces del router con direcciones IP correspondientes a cada red. También se asignaron direcciones IP, máscaras de subred y gateways a las computadoras, de acuerdo con la red a la que pertenecían.

Una vez terminada la configuración, se realizaron pruebas de ping entre las computadoras de ambas redes, comprobando que la comunicación podía realizarse a través del router.

Finalmente, se preparó un script en Python para conectarse mediante Telnet al router y consultar información como el estado de sus interfaces y la tabla de enrutamiento.

## Evidencias

Como evidencia del desarrollo de la práctica se incluirán capturas de pantalla de los siguientes elementos:

- Topología 1 creada en GNS3, mostrando la conexión entre los dos routers.
- Configuración de las interfaces y nombres de los routers.
- Pruebas de conectividad mediante ping entre los routers.
- Prueba de conexión Telnet desde PowerShell.
- Topología 2 correspondiente a la red LAN.
- Topología 3 mostrando el router, los switches y las computadoras de ambas redes.
- Pruebas de ping entre las computadoras de las dos redes.
- Ejecución de los scripts de Python en la terminal.
- Resultados de los comandos de consulta ejecutados desde Python.

## Problemas y soluciones

Durante el desarrollo de la práctica se presentaron diferentes dificultades que hicieron necesario revisar las configuraciones y realizar ajustes para poder continuar.

Uno de los problemas fue comprender cómo se realizaba la conexión Telnet hacia los routers de GNS3, ya que no bastaba con tener la topología conectada, sino que también era necesario identificar la dirección IP y el puerto correctos para acceder a la consola del dispositivo.

Para comprobar que la conexión Telnet estuviera disponible, se utilizó PowerShell con el comando `Test-NetConnection`, mediante el cual se verificó que el puerto correspondiente aceptara conexiones. Esto ayudó a identificar que la conexión hacia el router sí estaba disponible.

Otra dificultad se presentó al ejecutar el script de Python, debido a que inicialmente se producía un error de tiempo de espera al intentar leer la respuesta del router. Aunque la conexión Telnet lograba establecerse, el programa no recibía la información de la manera esperada. Para solucionar este problema, se realizaron ajustes en la forma de enviar los comandos, se agregó un salto de línea inicial y se utilizaron pausas cortas para darle tiempo al router de responder, además de cambiar el método de lectura de datos.

También fue necesario aprender a configurar correctamente las interfaces de los routers, asignando las direcciones IP y utilizando el comando `no shutdown` para habilitarlas. Esto permitió que las interfaces pudieran funcionar y que se realizaran las pruebas de conectividad.

En la tercera topología, una de las partes más importantes fue comprender cómo un router permite la comunicación entre dos redes diferentes. Para ello, se configuró una interfaz para cada LAN y se establecieron las direcciones de gateway en las computadoras, lo que permitió que los paquetes pudieran enviarse hacia la otra red.

A pesar de las dificultades, se logró avanzar en la configuración de las topologías, realizar pruebas de conectividad y trabajar con los scripts de Python para la automatización de consultas de red.

## Conclusiones


