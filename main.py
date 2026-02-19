from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class EmailInput(BaseModel):
    sender: str
    subject: str
    body: str

@app.get("/")
def health():
    return {"status": "API running"}

@app.post("/process-email")
def process_email(data: EmailInput):
    return {
        "authorized": True,
        "message": "Email procesado",
        "sender": data.sender
    }
