from fastapi import FastAPI



app = FastAPI()
tasks= []

@app.get("/")
async def list_tasks():
    return ("hello bronte")
