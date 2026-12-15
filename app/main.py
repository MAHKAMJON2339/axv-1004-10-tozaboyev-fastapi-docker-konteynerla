# Loyiha: FastAPI + Docker Konteynerlashtirilgan Vazifalar (TaskFlow) API
# Muallif: Tozaboyev Eldorbek Xamid o'g'li (1004-guruh, 10-sinf)

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
import sqlite3
from app.config import APP_NAME, DB_PATH

app = FastAPI(title=APP_NAME, version="2.0.0")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                priority TEXT DEFAULT 'medium',
                done INTEGER DEFAULT 0
            )
        """)

init_db()

class TaskIn(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")

@app.get("/health")
def health():
    return {"status": "ok", "service": APP_NAME}

@app.get("/api/tasks")
def list_tasks(priority: str | None = Query(default=None)):
    with sqlite3.connect(DB_PATH) as conn:
        if priority:
            rows = conn.execute("SELECT id, title, priority, done FROM tasks WHERE priority=?", (priority,)).fetchall()
        else:
            rows = conn.execute("SELECT id, title, priority, done FROM tasks ORDER BY id DESC").fetchall()
    return [{"id": r[0], "title": r[1], "priority": r[2], "done": bool(r[3])} for r in rows]

@app.post("/api/tasks", status_code=201)
def create_task(task: TaskIn):
    with sqlite3.connect(DB_PATH) as conn:
        cur = conn.execute("INSERT INTO tasks(title, priority) VALUES (?,?)", (task.title, task.priority))
        return {"id": cur.lastrowid, "title": task.title, "priority": task.priority, "done": False}

@app.patch("/api/tasks/{task_id}/toggle")
def toggle_task(task_id: int):
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute("SELECT done FROM tasks WHERE id=?", (task_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Vazifa topilmadi")
        new_val = 0 if row[0] else 1
        conn.execute("UPDATE tasks SET done=? WHERE id=?", (new_val, task_id))
    return {"id": task_id, "done": bool(new_val)}
