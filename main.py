from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Starter Backend API")


class RecordInput(BaseModel):
    name: str
    status: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/validate-record")
def validate_record(record: RecordInput):
    cleaned_name = record.name.strip()
    return {
        "valid": bool(cleaned_name),
        "name": cleaned_name,
        "status": record.status.strip().lower(),
    }
