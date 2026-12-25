from fastapi import FastAPI
from dotenv import load_dotenv
from src.routes import user_route
from src.db import Base, engine

load_dotenv()

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(user_route.router)


@app.get("/")
def read_root():
    return {"message": "Hello World"}
