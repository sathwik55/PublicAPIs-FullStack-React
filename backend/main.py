from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Enable CORS for your React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dictionary of 10 sample public APIs
API_LIST = {
    "products": "https://fakestoreapi.com/products",
    "countries": "https://restcountries.com/v3.1/all",
    "universities": "http://universities.hipolabs.com/search?country=India",
    "books": "https://openlibrary.org/subjects/love.json?limit=5",
    "crypto": "https://api.coindesk.com/v1/bpi/currentprice.json",
    "randomuser": "https://randomuser.me/api/?results=5",
    "dog": "https://dog.ceo/api/breeds/image/random/5",
    "cat": "https://api.thecatapi.com/v1/images/search?limit=5",
    "jokes": "https://official-joke-api.appspot.com/jokes/ten",
    "weather": "https://api.open-meteo.com/v1/forecast?latitude=35&longitude=139&current_weather=true"
}

@app.get("/apis")
def get_api_list():
    """Return available API names"""
    return {"available_apis": list(API_LIST.keys())}

@app.get("/fetch/{api_name}")
def fetch_api_data(api_name: str):
    """Fetch data from selected API"""
    if api_name not in API_LIST:
        return {"error": "API not found"}
    response = requests.get(API_LIST[api_name])
    return response.json()
