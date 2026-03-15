from fastapi import APIRouter
from pydantic import BaseModel

rutas = APIRouter()
class user(BaseModel) :
    id: int
    per:str
    
    ##Consultar parametros enviados 
@rutas.get("/users/{per}")
async def ver_users(id, per):
    return {"Identificador":id, "persona":per}

    ##Enviar parametros
@rutas.post("/users")
async def enviar_users(user: user):
    return user

    #Actualizar parametro
@rutas.put("/users/{id}")
async def actualizar_users(id: int, user: user):
    return {
        "mensaje": "Usuario actualizado",
        "id": id,
        "datos_actualizados": user
    }
    

# Eliminar un usuario
@rutas.delete("/users")
async def eliminar_usuario(id: int, user:user):
    return {"mensaje": "Usuario eliminado exitosamente"}