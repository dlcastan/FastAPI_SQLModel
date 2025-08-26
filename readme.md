# API de Tienda - FastAPI + SQLModel

Una API REST simple para gestión de productos de una tienda, construida con FastAPI y SQLModel.

## Descripción

Esta API permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) sobre productos de una tienda. Los datos se almacenan en una base de datos SQLite local y se inicializa automáticamente con datos de ejemplo desde un archivo JSON.

## Características

- ✅ API REST completa con FastAPI
- ✅ Base de datos SQLite con SQLModel
- ✅ Operaciones CRUD para productos
- ✅ Inicialización automática de datos
- ✅ Documentación automática con Swagger UI
- ✅ Validación de datos con Pydantic

## Requisitos

- Python 3.7+
- FastAPI
- SQLModel
- Uvicorn (servidor ASGI)

## Instalación

1. Clona el repositorio:
```bash
git clone <url-del-repositorio>
cd <nombre-del-directorio>
```

2. Instala las dependencias:
```bash
pip install fastapi sqlmodel uvicorn
```

## Estructura de Archivos

```
.
├── main_sql.py              # Código principal de la API
├── dataset_tienda.json      # Datos iniciales para la base de datos
├── database.db             # Base de datos SQLite (se crea automáticamente)
└── README.md               # Este archivo
```

## Uso

### Ejecutar la aplicación

```bash
uvicorn main_sql:app --reload
```

La API estará disponible en: `http://localhost:8000`

### Documentación interactiva

Una vez que la aplicación esté ejecutándose, puedes acceder a:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Endpoints Disponibles

### GET /productos
Obtiene todos los productos disponibles.

**Respuesta:**
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "nombre": "Cien años de soledad",
      "descripcion": "Novela de realismo mágico escrita por Gabriel García Márquez",
      "categoria": "novela",
      "precio": 3200.5,
      "stock": 12
    }
  ],
  "message": null
}
```

### POST /productos
Crea un nuevo producto.

**Cuerpo de la petición:**
```json
{
  "nombre": "Nuevo Libro",
  "descripcion": "Descripción del libro",
  "categoria": "ficción",
  "precio": 2000.0,
  "stock": 10
}
```

### PUT /productos/{id}
Actualiza un producto existente.

**Parámetros:**
- `id`: ID del producto a actualizar

**Cuerpo de la petición:**
```json
{
  "nombre": "Libro Actualizado",
  "descripcion": "Nueva descripción",
  "categoria": "nueva categoría",
  "precio": 2500.0,
  "stock": 15
}
```

### DELETE /productos/{id}
Elimina un producto por su ID.

**Parámetros:**
- `id`: ID del producto a eliminar

## Modelo de Datos

### Producto
```python
class Producto(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    categoria: str
    precio: float
    stock: int
```

## Datos Iniciales

El archivo `dataset_tienda.json` contiene datos de ejemplo que se cargan automáticamente al iniciar la aplicación por primera vez. Incluye:

- **Libros**: 3 productos de ejemplo (libros)
- **Clientes**: 2 clientes de ejemplo (no utilizados actualmente en la API)
- **Órdenes**: 2 órdenes de ejemplo (no utilizadas actualmente en la API)

## Funcionamiento Interno

1. **Inicialización**: Al ejecutar la aplicación, se crea automáticamente la base de datos SQLite y se cargan los datos iniciales desde `dataset_tienda.json` si la base de datos está vacía.

2. **Base de Datos**: Se utiliza SQLite como base de datos local, que se almacena en el archivo `database.db`.

3. **ORM**: SQLModel (basado en SQLAlchemy y Pydantic) maneja las operaciones de base de datos y la validación de datos.

4. **API**: FastAPI proporciona el framework web con documentación automática y validación de tipos.

## Desarrollo

Para desarrollo, puedes usar el flag `--reload` para que la aplicación se reinicie automáticamente cuando detecte cambios en el código:

```bash
uvicorn main_sql:app --reload --host 0.0.0.0 --port 8000
```

## Notas

- La aplicación está configurada con `echo=True` en el motor de base de datos, por lo que verás las consultas SQL en la consola durante el desarrollo.
- Los datos se persisten en el archivo `database.db` entre ejecuciones.
- La inicialización de datos solo ocurre si la tabla de productos está vacía.