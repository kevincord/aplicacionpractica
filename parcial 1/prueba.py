from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

class RegistroUsuario(BaseModel):
    nombre: str = Field(..., min_length=3)
    correo: EmailStr
    edad: int = Field(..., gt=0, lt=120)

@app.post("/usuarios")
def registrar(usuario: RegistroUsuario):
    if usuario.nombre.lower() == "admin":
        raise HTTPException(status_code=400, detail="Nombre reservado")
    return {"mensaje": "Usuario creado correctamente", "usuario": usuario}