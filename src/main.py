from fastapi import FastAPI

from src.api.routers import users

app = FastAPI(title="Clean API")
app.include_router(users.router)

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)