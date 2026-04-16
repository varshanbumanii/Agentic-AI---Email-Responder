from fastapi import FastAPI
from pydantic import BaseModel

from router import route_email
from memory import get_logs

app = FastAPI()


class EmailRequest(BaseModel):
    user_email: str
    message: str


@app.get("/")
def home():
    return {"message": "AI Email Support System Running 🚀"}


@app.post("/respond")
def respond(data: EmailRequest):
    category, response = route_email(data.user_email, data.message)

    return {
        "category": category,
        "response": response
    }


@app.get("/logs")
def logs():
    return get_logs()