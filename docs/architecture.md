# 🏗️ Arquitectura del sistema

## 📌 Descripción de la arquitectura

El sistema HairBook está basado en una arquitectura cliente-servidor, donde un cliente realiza solicitudes HTTP a una API REST encargada de gestionar la lógica del negocio.

La API fue desarrollada utilizando FastAPI, lo que permite definir endpoints de forma sencilla, validar datos de entrada y generar documentación interactiva mediante OpenAPI.

Para este MVP, los datos se almacenan en memoria, permitiendo demostrar el funcionamiento del sistema sin necesidad de una base de datos.

---
## 🧠 Decisión arquitectónica principal

Se decidió utilizar **FastAPI como framework principal para la API**.

### Justificación

Esta decisión se tomó debido a que FastAPI permite:

- Definir endpoints de forma rápida y clara.
- Validar automáticamente los datos de entrada mediante Pydantic.
- Generar documentación interactiva automáticamente (Swagger/OpenAPI), lo cual facilita las pruebas del sistema.
- Implementar un MVP funcional en menor tiempo, cumpliendo con los requisitos del proyecto.

Además, FastAPI es un framework moderno ampliamente utilizado en el desarrollo de APIs, lo que lo hace una elección adecuada para este tipo de sistema.

---

## 📌 Decisiones adicionales

### Uso de almacenamiento en memoria
Se decidió utilizar listas en memoria en lugar de una base de datos para simplificar la implementación del MVP y enfocarse en el flujo principal del negocio.

### Arquitectura cliente-servidor
Se adoptó este modelo para separar responsabilidades entre cliente y servidor, permitiendo mayor claridad y escalabilidad futura.

### Validación con Pydantic
Se implementó validación automática de datos para asegurar que la información enviada a la API cumpla con el formato esperado.

### Sin autenticación en el MVP
No se incluyó autenticación ya que el objetivo principal es demostrar el flujo de gestión de citas. Esto puede agregarse en futuras versiones.


## 🧩 Responsabilidades por componente

### 🔹 Cliente
- Realiza solicitudes HTTP a la API
- Puede ser un navegador, Swagger o Postman
- Permite probar los endpoints del sistema

### 🔹 API REST (FastAPI)
- Expone los endpoints del sistema
- Recibe y responde solicitudes HTTP
- Gestiona la comunicación con la lógica de negocio

### 🔹 Lógica de negocio
- Valida los datos de entrada
- Gestiona la creación de citas
- Controla la disponibilidad de horarios
- Permite consultar y actualizar citas

### 🔹 Almacenamiento (en memoria)
- Guarda temporalmente las citas en listas
- Simula persistencia de datos

---

## 🔄 Diagrama de arquitectura

```mermaid
flowchart LR
    Cliente["Cliente\n(Navegador / Postman / Swagger)"]
    API["API REST\n(FastAPI)"]
    Logica["Lógica de negocio\n(Validación / Citas / Horarios)"]
    Datos["Almacenamiento\n(Listas en memoria)"]

    Cliente -->|"HTTP Request"| API
    API --> Logica
    Logica --> Datos
    Datos --> Logica
    Logica --> API
    API -->|"HTTP Response"| Cliente