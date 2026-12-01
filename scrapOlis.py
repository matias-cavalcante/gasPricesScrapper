import requests
from cityRegion import getRegionByCity

def scrape_olis_stations():
    url = "https://ob.olis.is/json/eldsneytisverd/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Referer": "https://ob.olis.is/"
    }
    
    stations_jsoned = {}
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"[DEBUG] Olís API Status Code: {response.status_code}")
        
        response.raise_for_status()
        data = response.json()
        
        # Debug print snippet of raw data structure
        print(f"[DEBUG] Olís raw data type: {type(data)}")
        
        # Handle different potential root JSON structures
        if isinstance(data, list):
            stations = data
        elif isinstance(data, dict):
            # Check common wrapper keys
            stations = data.get("stations") or data.get("results") or data.get("data") or []
        else:
            stations = []

        print(f"[DEBUG] Found {len(stations)} stations in Olís payload.")
        
        for station in stations:
            if not isinstance(station, dict):
                continue
                
            # Extract name using fallback keys
            name_raw = station.get("name") or station.get("StationName") or station.get("Title") or station.get("stadur")
            if not name_raw:
                continue
                
            station_name = str(name_raw).strip().lower().replace(',', '')
            
            # Extract fuel values safely
            bensin_val = station.get("bensin95") or station.get("Petrol95") or station.get("bensin") or station.get("bensin95_gea")
            disel_val = station.get("diesel") or station.get("Disel") or station.get("disel")
            
            bensin = float(bensin_val) if bensin_val is not None else 0.0
            disel = float(disel_val) if disel_val is not None else 0.0
            
            stations_jsoned[station_name] = {
                'region': getRegionByCity(station_name),
                'bensin': bensin,
                'disel': disel
            }
            
    except Exception as e:
        print(f"[ERROR] Failed fetching/parsing Olís/ÓB data: {e}")
        
    return stations_jsoned

if __name__ == "__main__":
    import json
    result = scrape_olis_stations()
    print(json.dumps(result, indent=2, ensure_ascii=False))
