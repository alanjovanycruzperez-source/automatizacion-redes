# Práctica 07 - Gestión de Datos, API REST y Pruebas Unitarias

## Objetivo de la actividad

Organizar y representar la información de los dispositivos de red mediante estructuras de datos en formato JSON, desarrollar funciones en Python para la consulta y validación de información, implementar pruebas unitarias para verificar su funcionamiento y diseñar la estructura inicial de una API REST para la administración de dispositivos de red. 【1-045fdc】

---

## Descripción de los datos utilizados

Durante esta práctica se trabajó con información obtenida de las topologías de red desarrolladas previamente en GNS3. Los dispositivos registrados incluyen computadoras, routers y switches, almacenando información relevante como identificador, nombre, tipo de dispositivo, dirección IP, máscara de red, estado y topología a la que pertenecen.

Toda la información fue almacenada en el archivo `data/dispositivos.json`, permitiendo su utilización dentro de los scripts desarrollados en Python. 【1-045fdc】

---

## Explicación de los formatos JSON, YAML y XML

### JSON

JSON (JavaScript Object Notation) es un formato ligero basado en pares clave-valor. Es fácil de leer tanto para las personas como para las aplicaciones y es ampliamente utilizado en APIs REST. 【1-045fdc】

### YAML

YAML es un formato que organiza la información mediante indentaciones. Su estructura es sencilla y facilita la lectura de archivos de configuración. 【1-045fdc】

### XML

XML utiliza etiquetas de apertura y cierre para representar la información de manera estructurada. Aunque es muy organizado, requiere una mayor cantidad de texto que JSON y YAML. 【1-045fdc】

### Comparación de formatos

| Formato | Características |
|----------|----------------|
| JSON | Ligero, fácil de procesar y muy utilizado en APIs |
| YAML | Legible y sencillo para configuraciones |
| XML | Estructurado y flexible, pero más extenso |

Para este proyecto se seleccionó JSON debido a su facilidad de integración con Python y las API REST. 【1-045fdc】

---

## Descripción de las funciones desarrolladas

### cargar_dispositivos(ruta)

Carga el contenido del archivo JSON y devuelve una lista con la información de los dispositivos registrados.

### buscar_dispositivo(dispositivos, identificador)

Busca un dispositivo utilizando su identificador único y devuelve sus datos si existe. En caso contrario devuelve `None`.

### validar_dispositivo(dispositivo)

Verifica que el dispositivo contenga todos los campos obligatorios y que estos tengan un formato válido antes de ser utilizados por el sistema. 【1-045fdc】

---

## Explicación de las pruebas unitarias

Se utilizaron pruebas unitarias mediante el módulo `unittest` de Python para verificar el correcto funcionamiento de las funciones desarrolladas.

Las pruebas implementadas fueron:

1. Buscar un dispositivo existente.
2. Buscar un dispositivo inexistente.
3. Validar un dispositivo correcto.
4. Validar un dispositivo incompleto.
5. Cargar dispositivos desde un archivo JSON.
6. Rechazar un dispositivo con nombre vacío.
7. Rechazar un dispositivo con dirección IP vacía.
8. Rechazar un dispositivo con un campo de tipo incorrecto.

Estas pruebas permiten comprobar que el sistema funciona correctamente y que es capaz de detectar errores en los datos proporcionados. 【1-045fdc】

---

## Comandos utilizados para ejecutar las pruebas

```bash
python -m unittest discover -s tests -v
```

Este comando ejecuta automáticamente todas las pruebas ubicadas dentro de la carpeta `tests`. 【1-045fdc】

---

## Resultados obtenidos

Los resultados obtenidos fueron satisfactorios, ya que las ocho pruebas unitarias finalizaron correctamente. Esto permitió comprobar que las funciones desarrolladas pueden cargar datos desde archivos JSON, buscar dispositivos existentes y validar correctamente la información registrada.

Además, se verificó que el sistema rechaza registros incompletos o con datos inválidos, garantizando una mejor integridad de la información. 【1-045fdc】

---

## Conceptos fundamentales de API REST

### ¿Qué es una API?

Una API es una interfaz que permite la comunicación e intercambio de información entre diferentes aplicaciones o sistemas. 【1-045fdc】

### ¿Qué es REST?

REST (Representational State Transfer) es un estilo de arquitectura utilizado para diseñar servicios web basados en solicitudes HTTP. 【1-045fdc】

### ¿Qué es un recurso?

Es la información que una API permite consultar o modificar. En este proyecto los dispositivos de red representan el recurso principal. 【1-045fdc】

### ¿Qué es un endpoint?

Es una dirección específica de una API que permite acceder a un recurso o ejecutar una operación determinada. 【1-045fdc】

### Métodos HTTP utilizados

- **GET:** Consultar información.
- **POST:** Registrar información.
- **PUT:** Actualizar información existente.
- **DELETE:** Eliminar información. 【1-045fdc】

---

## Tabla de endpoints propuestos

| Método | Endpoint | Función |
|----------|----------|----------|
| GET | /api/dispositivos | Consultar todos los dispositivos |
| GET | /api/dispositivos/{id} | Consultar un dispositivo específico |
| POST | /api/dispositivos | Registrar un nuevo dispositivo |
| PUT | /api/dispositivos/{id} | Actualizar información de un dispositivo |
| DELETE | /api/dispositivos/{id} | Eliminar un dispositivo |

### Descripción de los endpoints

#### GET /api/dispositivos

- Consulta todos los dispositivos registrados.
- Respuesta esperada: lista de dispositivos en formato JSON.
- Código HTTP: 200 OK.

#### GET /api/dispositivos/{id}

- Consulta un dispositivo por su identificador.
- Respuesta esperada: datos del dispositivo solicitado.
- Códigos HTTP: 200 OK o 404 Not Found.

#### POST /api/dispositivos

- Registra un nuevo dispositivo.
- Respuesta esperada: confirmación de creación.
- Códigos HTTP: 201 Created o 400 Bad Request.

#### PUT /api/dispositivos/{id}

- Actualiza la información de un dispositivo.
- Respuesta esperada: confirmación de actualización.
- Códigos HTTP: 200 OK o 404 Not Found.

#### DELETE /api/dispositivos/{id}

- Elimina un dispositivo registrado.
- Respuesta esperada: confirmación de eliminación.
- Códigos HTTP: 200 OK, 204 No Content o 404 Not Found. 【1-045fdc】

---

## Conclusiones del equipo

Alan Jovany Cruz Pérez: 
En esta práctica aprendí la importancia de mantener la información de los dispositivos de red organizada y estructurada. Conocí diferentes formatos para representar datos, como JSON, YAML y XML, y sus principales características. También comprendí que cada formato tiene una manera distinta de organizar la información. JSON me pareció una opción sencilla porque es fácil de leer y trabajar con él en Python. Estos conocimientos me ayudarán a manejar mejor los datos y facilitar su intercambio entre diferentes sistemas.

Danna Paola Pacheco Marquez: 
Durante esta práctica aprendí cómo funcionan las pruebas unitarias y cómo utilizarlas en Python mediante el módulo unittest. Comprendí que permiten comprobar si las funciones realizan correctamente las tareas para las que fueron creadas. También aprendí a realizar pruebas con datos correctos e incorrectos para identificar posibles errores. Esto me permitió entender que no basta con escribir código, sino que también es necesario comprobar su funcionamiento. Así podemos corregir problemas antes de continuar con el desarrollo de un programa más grande.

Flor Lizbeth Estrada Hernandez: 
En esta práctica aprendí los conceptos básicos de las API y la manera en que permiten la comunicación entre diferentes aplicaciones. Conocí qué es un api rest, qué son los recursos y cómo funcionan los endpoints. También comprendí la utilidad de los métodos http get, post, put y delete para consultar, registrar, actualizar y eliminar información. Esto me ayudó a entender cómo se puede administrar la información de los dispositivos de red mediante solicitudes. Considero que estos conocimientos serán útiles para desarrollar aplicaciones que trabajen con datos de manera organizada.

