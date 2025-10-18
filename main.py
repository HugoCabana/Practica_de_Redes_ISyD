from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI()

class FileData(BaseModel):
    name: str
    content: str

@app.get("/")
async def prueba_root():
    return {"message": "Bienvenido a mi API de gestión de archivos. Hugo Cabaña"}

@app.post("/files/")
async def create_file(file: FileData):
    os.makedirs("files", exist_ok=True)
    file_path = os.path.join("files", file.name)
    with open(file_path, "w") as f:
        f.write(file.content)
    return {"message": f"El archivo '{file.name}' fue creado exitosamente."}

@app.get("/files/")
async def list_files():
    os.makedirs("files", exist_ok=True)
    return {"files": os.listdir("files")}

@app.get("/files/{file_name}")
async def read_file(file_name: str):
    file_path = os.path.join("files", file_name)
    if not os.path.exists(file_path):
        return {"error": f"El archivo '{file_name}' no existe."}
    with open(file_path, "r") as f:
        content = f.read()
    return {"name": file_name, "content": content}
