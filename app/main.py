from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Demo DevOps API", version="1.0.0")

@app.get("/")
def read_root():
    return {
        "message": "¡Hola!  Esta es una API de demostración para DevOps",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "demo-devops-api"}

@app.get("/users")
def get_users():
    return {
        "users": [
            {"id": 1, "name":  "Juan Pérez", "email": "juan@example.com"},
            {"id": 2, "name": "María García", "email": "maria@example.com"}
        ]
    }

@app.post("/users")
def create_user(user_data: dict):
    return {
        "message": "Usuario creado exitosamente",
        "user": user_data,
        "id": 123
    }