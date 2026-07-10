from dotenv import load_dotenv
load_dotenv()

from async_rag_server.server import app
import uvicorn
import subprocess



def main():
    workers = []
    
    # start 3 workers for parallel job processing
    for i in range(3):
        worker = subprocess.Popen(
            ["uv", "run", "rq", "worker", "--url", "redis://localhost:6379","--worker-class", "rq.SimpleWorker"]
        )
        workers.append(worker)
        print(f"Worker {i+1} started")
    
    try:
        uvicorn.run(app, host="0.0.0.0", port=8000)
    finally:
        for worker in workers:
            worker.terminate()
            worker.wait()
        print("All workers stopped")


if __name__ == "__main__":
    main()