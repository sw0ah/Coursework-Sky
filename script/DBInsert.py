import psycopg2
from config import DB_config

insert_Country = """
    INSERT INTO countries (country, latitude_centre, longtitude_centre,
            bbox_min_lat, bbox_max_lat, bbox_min_lon, bbox_max_lon)
    VALUES (%(country)s, %(latitude_centre)s, %(longtitude_centre)s,
            %(bbox_min_lat)s, %(bbox_max_lat)s, %(bbox_min_lon)s, %(bbox_max_lon)s)
    ON CONFLICT (country) DO UPDATE
        SET latitude_centre = EXCLUDED.latitude_centre,
            longtitude_centre = EXCLUDED.longtitude_centre,
            bbox_min_lat = EXCLUDED.bbox_min_lat,
            bbox_max_lat = EXCLUDED.bbox_max_lat,
            bbox_min_lon = EXCLUDED.bbox_min_lon,
            bbox_max_lon = EXCLUDED.bbox_max_lon
    RETURNING id
"""

insert_Flight = """
    INSERT INTO flights (icao24, callsign, origin_country, country_id, ts,
            latitude, longtitude, altitude, velocity, heading, vertical_rate, on_ground)
    VALUES (%(icao24)s, %(callsign)s, %(origin_country)s, %(country_id)s, %(ts)s,
            %(latitude)s, %(longtitude)s, %(altitude)s, %(velocity)s,
            %(heading)s, %(vertical_rate)s, %(on_ground)s)
"""

insert_Update = """
    TRUNCATE TABLE flights, countries RESTART IDENTITY CASCADE 
"""

def DBinsert_connection():
    return psycopg2.connect(**DB_config)

def update_db(cursor):
    cursor.execute(insert_Update)

def save_country(cursor, geo: dict) -> int:
    cursor.execute(insert_Country, geo)


def save_flight(cursor, flights: list[dict], country_id: int):
    for flight in flights:
        flight["country_id"] = country_id
        cursor.execute(insert_Flight, flight)