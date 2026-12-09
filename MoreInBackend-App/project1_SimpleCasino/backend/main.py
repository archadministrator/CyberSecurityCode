from fastapi import FastAPI

app = FastAPI()

@app.get("/", tags=["root"])
def root():
    return {"message": "Hello World"}
