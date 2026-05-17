from fastapi import FastAPI
import uvicorn
from src.genome_project.auth import auth_controller
from src.genome_project.assesments import assessment_controller
from src.genome_project.payment import pay_controller
from src.genome_project.users import user_controller
from src.genome_project.modules import *
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_controller.router)
app.include_router(assessment_controller.router)
app.include_router(pay_controller.router)
app.include_router(user_controller.router)
def start():
    uvicorn.run("src.genome_project.main:app", host="127.0.0.1", port=8000, reload=True)