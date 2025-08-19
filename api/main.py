from fastapi import FastAPI, UploadFile

app = FastAPI()

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.post("/upload")
async def upload_pdf(file: UploadFile):
    # placeholder
    return {"filename": file.filename}
