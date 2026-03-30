from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="HairBook API")

# MODELOS =====
class Cita(BaseModel):
    nombre: str
    hora: str

class Estado(BaseModel):
    estado: str

# ===== DATOS =====
horarios = ["10:00", "11:00", "12:00"]
citas = []

# ENDPOINTS ====

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/horarios")
def ver_horarios():
    ocupados = [c["hora"] for c in citas]
    return [h for h in horarios if h not in ocupados]

@app.post("/citas")
def crear_cita(cita: Cita):
    if cita.hora not in horarios:
        raise HTTPException(status_code=400, detail="Hora inválida")

    if cita.hora in [c["hora"] for c in citas]:
        raise HTTPException(status_code=400, detail="Hora ocupada")

    nueva = {
        "id": len(citas) + 1,
        "nombre": cita.nombre,
        "hora": cita.hora,
        "estado": "activa"
    }

    citas.append(nueva)
    return nueva

@app.get("/citas/{id}")
def obtener_cita(id: int):
    for c in citas:
        if c["id"] == id:
            return c
    raise HTTPException(status_code=404, detail="No encontrada")

@app.put("/citas/{id}")
def cambiar_estado(id: int, estado: Estado):
    for c in citas:
        if c["id"] == id:
            c["estado"] = estado.estado
            return c
    raise HTTPException(status_code=404, detail="No encontrada")