import requests
from config import URL_Nominathim, headers

def get_country_geo(country: str):
    params = {
        "q": country,
        "format": "json",
        "limit": 1
    }
    info = requests.get(URL_Nominathim, params, headers=headers, timeout=30)
    data = info.json()


    item = data[0]
    bbox = item.get("boundingbox") or [None] * 4

    return {
        "country": item.get("display_name"),
        "latitude_centre": float(item["lat"]),
        "longtitude_centre": float(item["lon"]),
        "bbox_min_lat": float(bbox[0]) if bbox[0] else None,
        "bbox_max_lat": float(bbox[1]) if bbox[1] else None,
        "bbox_min_lon": float(bbox[2]) if bbox[2] else None,
        "bbox_max_lon": float(bbox[3]) if bbox[3] else None
    }