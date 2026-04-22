import os
import requests
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

API_KEY = "20a5c344e9cbc7eb"

# Endpoint base
BASE_URL = "https://ucdpapi.pcr.uu.se/api/gedevents/25.1"

# Headers con token
headers = {
    "x-ucdp-access-token": API_KEY
}

# Parámetros (puedes ajustar paginación)
params = {
    "pagesize": 100,
    "page": 1
}

def get_data():
    response = requests.get(BASE_URL, headers=headers, params=params)
    
    if response.status_code != 200:
        print("Error:", response.status_code)
        return None
    
    return response.json()

def filter_usa_iran(data):
    results = data.get("Result", [])
    
    filtered = []
    
    for event in results:
        side_a = event.get("side_a", "")
        side_b = event.get("side_b", "")
        country = event.get("country", "")
        
        # Filtro básico USA vs IRAN
        if (
            ("United States" in side_a or "United States" in side_b or "United States" in country)
            and
            ("Iran" in side_a or "Iran" in side_b or "Iran" in country)
        ):
            filtered.append(event)
    
    return filtered

def main():
    data = get_data()
    
    if not data:
        return
    
    events = filter_usa_iran(data)
    
    print(f"Eventos encontrados: {len(events)}\n")
    
    for e in events:
        print({
            "id": e.get("id"),
            "year": e.get("year"),
            "country": e.get("country"),
            "side_a": e.get("side_a"),
            "side_b": e.get("side_b")
        })

if __name__ == "__main__":
    main()