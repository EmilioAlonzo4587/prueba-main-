# 💇 HairBook

Sistema de gestión de citas para una peluquería donde los clientes pueden agendar citas en línea.

---

## 📌 Descripción

HairBook es una plataforma que permite a los clientes reservar citas en una peluquería de manera digital, mientras que el administrador puede gestionar las citas y horarios disponibles.

Este proyecto implementa un **MVP de API REST**, enfocándose en el flujo principal del negocio: la gestión de citas.

---

## 🎯 Problema que resuelve

En muchas peluquerías, la gestión de citas se realiza de forma manual, lo que provoca:

- Pérdida de información
- Doble asignación de horarios
- Falta de control sobre las citas

HairBook se centra enn permitir centralizar y organizar estas operaciones mediante una API.

---

## ⚙️ Funcionalidades principales

- Registro de usuarios *(no implementado en MVP)*
- Inicio de sesión *(no implementado en MVP)*
- Visualización de horarios disponibles
- Agendamiento de citas
- Gestión de citas

---

## 🧱 Arquitectura

El sistema sigue una arquitectura cliente-servidor:

- Cliente: Postman, navegador o Swagger
- API: FastAPI
- Lógica de negocio: gestión de citas
- Almacenamiento: en memoria

📄 Ver más en: `docs/architecture.md`

---

## Endpoints del MVP

- POST `/appointments` → Crear cita  
- GET `/appointments` → Listar citas  
- GET `/appointments/{id}` → Obtener cita  
- PUT `/appointments/{id}` → Actualizar estado  

---

## Endpoint adicional del flujo principal

- GET /horarios → Obtener horarios disponibles 

Este endpoint permite mejorar el sistema, el cual permite consultar la disponibilidad antes de crear una cita.

## 📚 Documentación

La documentación del sistema se encuentra en la carpeta **docs**:

- 📘 [System Brief](docs/system-brief.md)
- 📋 [Requerimientos y Backlog](docs/requirements.md)
- 🏗️ [Arquitectura](docs/architecture.md)
- 📡 [OpenAPI](docs/api/openapi.yaml)

---

## 🧪 Ejecución de la API

```bash
cd api
py -m uvicorn main:app --reload