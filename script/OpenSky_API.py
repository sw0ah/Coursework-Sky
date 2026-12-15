import requests
from config import URL_OpenSky, headers

def get_flights_in_country(min_lat, min_lon, max_lat, max_lon):
    params = {
        "lamin": min_lat,
        "lomin": min_lon,
        "lamax": max_lat,
        "lomax": max_lon
    }

    info = requests.get(URL_OpenSky, params=params, headers=headers)
    info.raise_for_status()
    data = info.json()

    states = data.get("states") or []
    flights = []
    for state in states:
        if state[6] is None or state[5] is None:
            continue
        flights.append({
            "icao24": state[0],
            "callsign": (state[1] or "").strip(),
            "origin_country": state[2],
            "ts": state[3] or state[4],
            "latitude": state[6],
            "longtitude": state[5],
            "altitude": state[7] or state[13],
            "velocity": state[9],
            "heading": state[10],
            "vertical_rate": state[11],
            "on_ground": state[8]
        })

    return flights