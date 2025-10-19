from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from services.cron import delete_old_records

load_dotenv()

scheduler = BackgroundScheduler()

async def lifespan(app: FastAPI):
    scheduler.add_job(delete_old_records, "interval", hours=5)
    scheduler.start()
    yield
    scheduler.shutdown()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


from routes.api import router
app.include_router(router)


@app.get("/")
async def home():
    return {"message": "Hey there! Welcome to the Resume Parser API."}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)