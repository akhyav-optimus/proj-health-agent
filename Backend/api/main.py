from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


app=FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

tea:List[Tea]=[]


@app.get("/")
def home():
    return {"message":"good health"}

