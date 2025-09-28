from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return{"message": "Ola, FastAPI funcionando no WSL!"}

@app.get("/tasks/{task_id}")
def read_tasks(task_id: int):
    return {"task_id": task_id, "status": "pendente"}