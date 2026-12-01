from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/profile/{user_id}")
async def profile(user_id: int):
    return {"user_id": user_id}

@app.get("/events/{event_id}")
async def event(event_id: int):
    return {"event_id": event_id}

@app.get("/debts/{debt_id}")
async def debt(debt_id: int):
    return {"debt_id": debt_id}