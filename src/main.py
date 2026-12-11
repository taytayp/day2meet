from fastapi import FastAPI
from workers import asgi

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

Default = asgi.entrypoint(app)
