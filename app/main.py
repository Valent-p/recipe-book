from fastapi import FastAPI
from app.api.v1.router import router as v1_router

# 1. Create a FastAPI instance
app = FastAPI()

app.include_router(router=v1_router)

# 2. Define a GET route for the root URL
@app.get("/")
def home():
    # 3. Return a dictionary (automatically converted to JSON)
    return {"status": "reachable"}

