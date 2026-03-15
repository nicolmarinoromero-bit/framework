from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from users import rutas

app = FastAPI()
app.include_router(rutas)




@app.get("/")
async def root():
    return {"message": "Hello World"}