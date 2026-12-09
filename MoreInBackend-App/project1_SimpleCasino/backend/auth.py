from fastapi import APIRouter

app = APIRouter()

@app.post("/register")
def register():
    pass

@app.post("/login")
def login():
    pass


