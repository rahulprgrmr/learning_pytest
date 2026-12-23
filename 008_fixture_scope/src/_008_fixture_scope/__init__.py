from fastapi import FastAPI

app = FastAPI()


@app.get("/ping")
def ping():
    return {"message": "pong"}


@app.get("/health")
def health():
    return {"status": "ok"}


def start_app():
    import uvicorn

    uvicorn.run("_008_fixture_scope:app", host="127.0.0.1", port=8000, reload=True)
