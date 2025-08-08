from fastapi import FastAPI
from pydantic import BaseModel
from llm_response import generate_health_info, analyse_sentiment  # fixed import

app = FastAPI()

class Patientdata(BaseModel):
    name: str
    age: int
    weight: float
    history: str
    symptoms: str

@app.post('/predict')
def prediction(data: Patientdata):
    datas = data.dict()  # Converts to dictionary
    generated_res = generate_health_info(datas)
    sentiment_res = analyse_sentiment(data.history)

    return {
        "AI Response": generated_res,
        "Condition Status": sentiment_res
    }
from fastapi import FastAPI
from pydantic import BaseModel
from llm import generate_health_info, analyse_sentiment  # fixed import

app = FastAPI()

class Patientdata(BaseModel):
    name: str
    age: int
    weight: float
    history: str
    symptoms: str

@app.post('/predict')
def prediction(data: Patientdata):
    datas = data.dict()  # Converts to dictionary
    generated_res = generate_health_info(datas)
    sentiment_res = analyse_sentiment(data.history)

    return {
        "AI Response": generated_res,
        "Condition Status": sentiment_res
    }
