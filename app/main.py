from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session 
from .models import Task
from .schemas import TaskSchema
from .database import SessionLocal, engine, Base


Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API esta rodando"}

 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks")
def create_tasks(task: TaskSchema, db: Session = Depends(get_db)):
    db_task = Task(title=task.title, description=task.description, completed=task.completed)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return db_query(Task).all()

@app.get("/tasks/{task_id}")
def get_tasks(task_id: int, db: Session = Depends(get_tasks)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if task:
        return task
    raise HTTPException(status_code=404, detail="Task nao responde")

@app.put("/tasks/{task_id}")
def update_task(task_id: int, update_task: TaskSchema, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task nao responde")
    task.title = updated_task.title
    task.description = update_task.description
    task.completed = update_task.completed
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_tasks)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task nao responde")
    db.delete(task)
    db.commit()
    return task