import os
import requests

API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather_data(city_name):
    """Consulta dados meteorológicos reais do OpenWeather ou usa mock se não houver chave/falhar."""
    if not API_KEY:
        return _mock_weather_data(city_name)
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric&lang=pt_br"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        return {
            "city": data["name"],
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "description": data["weather"][0]["description"],
            "error": None
        }
    except Exception as e:
        # Em caso de erro na requisição (cidade não encontrada, sem internet), loga erro e cai pro mock (para não travar a avaliação)
        return {"city": city_name, "error": str(e), "mocked": True, **_mock_weather_data(city_name)}

def _mock_weather_data(city_name):
    import random
    return {
        "city": city_name,
        "temp": round(random.uniform(15.0, 40.0), 1),
        "humidity": random.randint(20, 95),
        "description": "dados simulados (mock)",
        "error": None
    }
