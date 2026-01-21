from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class WeatherData(BaseModel):
    temperatures: List[float]

@app.post("/weather")
def calculate_weather(data: WeatherData):
    avg_temp = sum(data.temperatures) / len(data.temperatures)
    min_temp = min(data.temperatures)
    max_temp = max(data.temperatures)

    return {
        "average": avg_temp,
        "minimum": min_temp,
        "maximum": max_temp
    }