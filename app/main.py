from fastapi import FastAPI
from app.routers import task
from app.routers import user, email,auth

app = FastAPI(
    title="AI Email Assistant API"
)

app.include_router(user.router)
app.include_router(email.router)
app.include_router(auth.router)
app.include_router(task.router)