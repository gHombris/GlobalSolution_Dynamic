def calculate_risk(weather_data):
    """
    Calcula o Score de Risco Climático (0 a 100).
    Regras simuladas baseadas em temperatura e umidade extremas.
    """
    score = 0
    temp = weather_data.get("temp", 25)
    humidity = weather_data.get("humidity", 50)
    
    # Risco por temperatura
    if temp > 35:
        score += 40
    elif temp > 30:
        score += 20
    elif temp < 10:
        score += 30
        
    # Risco por umidade (seca extrema ou chuva/praga)
    if humidity < 30:
        score += 40
    elif humidity > 85:
        score += 30
        
    # Cap do score em 100
    score = min(score, 100)
    
    # Classificação
    if score >= 70:
        level = "ALTO"
    elif score >= 40:
        level = "MÉDIO"
    else:
        level = "BAIXO"
        
    return {
        "score": score,
        "level": level,
        "details": f"Temp: {temp}°C | Umidade: {humidity}%"
    }
