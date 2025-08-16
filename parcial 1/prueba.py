from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

class Usuario(BaseModel):
    nombre: str = Field(min_length=3)
    correo: EmailStr
    edad: int = Field(gt=0, lt=120)

@app.post("/usuarios")
def crear(u: Usuario):
    if u.nombre.lower() == "admin":  
        raise HTTPException(status_code=400, detail="Nombre reservado")
   
    return {"msg": "ok", "usuario": u}
