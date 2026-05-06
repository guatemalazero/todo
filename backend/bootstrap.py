from fastapi import FastAPI
from api.endpoints.tasks_crud import router as tasks_crud_router
from fastapi.middleware.cors import CORSMiddleware

# Main App
app = FastAPI()

# App Routers
app.include_router(tasks_crud_router)

# App Middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)