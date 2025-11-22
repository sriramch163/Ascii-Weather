from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
import json
from app.weather_service import fetch_weather
from app.display import choose_ascii_art, choose_quote

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Load states/cities JSON
with open("states_cities.json", "r") as f:
    STATES_CITIES = json.load(f)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "states": list(STATES_CITIES.keys()), "cities": STATES_CITIES}
    )


@app.get("/weather", response_class=PlainTextResponse)
def weather(state: str, city: str, units: str = "metric"):
    try:
        data = fetch_weather(city, units)  # Fetch weather for selected city
    except Exception as e:
        return f"""
❌ ERROR FETCHING WEATHER
State : {state}
City  : {city}

Reason: {str(e)}
"""

    art = choose_ascii_art(data["main"])
    quote = choose_quote(data["main"])
    symbol = "°C" if units == "metric" else "°F"

    return f"""
{art}

State       : {state}
City        : {data['name']}
Condition   : {data['description'].capitalize()} ({data['main']})
Temperature : {data['temp']}{symbol}
Feels like  : {data['feels_like']}{symbol}
Humidity    : {data['humidity']}%

"{quote}"
"""


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
