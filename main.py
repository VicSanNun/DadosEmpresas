from fastapi import FastAPI, Depends

app = FastAPI(title="FastAPI Clean Architecture Example")

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Clean Architecture!"}
