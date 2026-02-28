

TaskFlow API - UMG Programación III
Descripción
TaskFlow es una API REST desarrollada en Python con FastAPI que implementa estructuras lineales en memoria:
- Lista Enlazada (Backlog)
- Pila (Undo)
- Cola (Processing Queue)

No utiliza base de datos. Todo funciona en memoria para enfocarse en estructuras de datos.
¿Qué se trabajó?
Se implementaron manualmente las siguientes estructuras:

Lista Enlazada (Backlog): inserción al final, búsqueda por ID, eliminación y recorrido.
Pila (Undo): push, pop y peek.
Cola (Queue): enqueue, dequeue y peek.
Arquitectura por Capas
Controller → Service → Repository → Model

Controller: Maneja HTTP.
Service: Lógica del negocio.
Repository: Implementación de estructuras en memoria.
Model: Entidades Task y Action.
Tecnologías utilizadas
Python 3.10+
FastAPI
Uvicorn
Cómo ejecutar el proyecto
1) Instalar dependencias:
pip install -r requirements.txt

2) Ejecutar servidor:
uvicorn app.main:app --reload --port 3000

Servidor disponible en: http://localhost:3000
Documentación Swagger
Disponible en: http://localhost:3000/docs
Endpoints
Backlog:
POST /backlog/tasks
GET /backlog/tasks
GET /backlog/tasks/{id}
DELETE /backlog/tasks/{id}

Undo:
POST /undo
GET /undo/peek
DELETE /undo

Queue:
POST /queue
GET /queue/next
DELETE /queue
Códigos de respuesta
201 → Creado
200 → Operación exitosa
204 → Eliminado sin contenido
400 → Solicitud inválida
404 → No encontrado
Autor
Cristian Cardona
UMG - Programación 
