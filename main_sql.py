from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Field, Session, create_engine, select
import json

app = FastAPI()

# Configuro DB
sqlite_file_name = "database.db"
engine = create_engine(f"sqlite:///{sqlite_file_name}", echo=True)

# Modelo Producto
class Producto(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    nombre: str
    descripcion: str
    categoria: str
    precio: float
    stock: int

# Creo tablas
SQLModel.metadata.create_all(engine)

# Inicializo la BD con el archivo JSON
def init_db():
    with Session(engine) as session:

        existing = session.exec(select(Producto)).all()
        if existing:
            return

        with open("dataset_tienda.json") as f:
            data = json.load(f)
            productos_iniciales = data["productos"]

        # Insertamos cada producto
        for p in productos_iniciales:
            producto = Producto(**p)
            session.add(producto)
        session.commit()

init_db()

# Endpoint GET /productos
@app.get("/productos")
def listar_productos():
    with Session(engine) as session:
        productos = session.exec(select(Producto)).all()
        return {
            "status": "success",
            "data": productos,
            "message": None
        }

# Endpoint POST /productos
@app.post("/productos")
def crear_producto(producto: Producto):
    with Session(engine) as session:
        session.add(producto)
        session.commit()
        session.refresh(producto)
        return {
            "status": "success",
            "data": producto,
            "message": "Producto creado exitosamente"
        }

# Endpoint PUT /productos/{id}
@app.put("/productos/{id}")
def actualizar_producto(id: int, nuevo: Producto):
    with Session(engine) as session:
        producto = session.get(Producto, id)
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        producto.nombre = nuevo.nombre
        producto.descripcion = nuevo.descripcion
        producto.categoria = nuevo.categoria
        producto.precio = nuevo.precio
        producto.stock = nuevo.stock

        session.commit()
        session.refresh(producto)
        return {
            "status": "success",
            "data": producto,
            "message": "Producto actualizado"
        }

# Endpoint DELETE /productos/{id}
@app.delete("/productos/{id}")
def eliminar_producto(id: int):
    with Session(engine) as session:
        producto = session.get(Producto, id)
        if not producto:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        session.delete(producto)
        session.commit()
        return {
            "status": "success",
            "message": f"Producto {id} eliminado"
        }
