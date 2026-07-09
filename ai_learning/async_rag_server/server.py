from fastapi import FastAPI
from .queues.worker import process_query
from pydantic import BaseModel
from rq.job import Job
from .client.rq_client import queue_client, redis_conn

app = FastAPI()


class ChatRequest(BaseModel):
    query: str


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/item/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.post("/chat")
def chat(chat_request: ChatRequest):
     job = queue_client.enqueue(process_query, chat_request.query)
     return {"message": "Query submitted", "job_id": job.id}

@app.get("/job/{job_id}")
def get_job_status(job_id: str):
    job = Job.fetch(job_id, connection=redis_conn)
    if job:
        return {"status": job.get_status(), "result": job.result}
    else:
        return {"status": "job_id not found", "result": None}

@app.get("/health")
def health_check():
    try:
        queue_client.connection.ping()
        return {
            "status": "healthy",
            "redis_status": "connected",
            "queue_status": "connected",
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "redis_status": "error",
            "queue_status": "error",
            "error": str(e),
        }


@app.get("/jobs")
def list_jobs():
    jobs = queue_client.jobs
    return {
        "total": len(jobs),
        "jobs": [
            {"id": job.id, "status": job.get_status(), "result": job.result}
            for job in jobs
        ]
    }

