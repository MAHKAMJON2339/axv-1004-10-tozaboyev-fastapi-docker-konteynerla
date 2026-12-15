# Loyiha: FastAPI + Docker Konteynerlashtirilgan Todo Microservice
# Muallif: Tozaboyev Eldorbek Xamid o'g'li (1004-guruh, 10-sinf)

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Dockerized Todo Microservice")
TODOS = []

class TodoItem(BaseModel):
    title: str
    done: bool = False

@app.get("/health")
def health():
    return {"status": "ok", "count": len(TODOS)}

@app.get("/todos")
def get_todos():
    return TODOS

@app.post("/todos", status_code=201)
def add_todo(item: TodoItem):
    record = {"id": len(TODOS) + 1, "title": item.title, "done": item.done}
    TODOS.append(record)
    return record

@app.patch("/todos/{todo_id}")
def toggle_todo(todo_id: int):
    for t in TODOS:
        if t["id"] == todo_id:
            t["done"] = not t["done"]
            return t
    raise HTTPException(status_code=404, detail="Vazifa topilmadi")
