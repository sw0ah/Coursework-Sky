import psycopg2
from config import DB_config

commands = ["0", "1", "2", "3", "4", "5"]


def DB_connection():
    return psycopg2.connect(DB_config)

def get_countries_and_aeroplanes_count(cursor):
    cursor.execute("""
    SELECT countries.country AS country, COUNT(flights.id) AS flights_count FROM countries  
    JOIN flights ON countries.id = flights.country_id
    GROUP BY countries.country
    """)
    rows = cursor.fetchall()

    for row in rows:
        print(*row)
    print()

def get_all_aeroplanes(cursor):
    cursor.execute("""
    SELECT callsign FROM flights
    """)

    rows = cursor.fetchall()
    callsigns = []

    for row in rows:
        callsigns.append(row[0])
    print(*callsigns, sep=", ")
    print()

def get_avg_speed(cursor):
    cursor.execute("""
    SELECT AVG(velocity) FROM flights
    """)

    rows = cursor.fetchall()
    speed = round(*rows[0], 1)

    print(f"{speed} м/с или {round(speed * 3.6, 1)} км/ч")
    print()

def get_aeroplanes_with_higher_speed(cursor):
    cursor.execute("""
        SELECT callsign FROM flights
        WHERE velocity > (SELECT AVG(velocity) FROM flights)
        """)

    rows = cursor.fetchall()
    callsigns = []

    for row in rows:
        callsigns.append(row[0])
    print(*callsigns, sep=", ")
    print()

def get_aeroplanes_with_keyword(cursor):
    like = input("Введите символы позывного самолёта: ")

    cursor.execute(f"""
    SELECT callsign FROM flights
    WHERE callsign LIKE '{like}%'
    """)

    rows = cursor.fetchall()
    callsigns = []

    if callsigns == []:
        print("Позывные с таками символами не найдены\n")
    else:
        for row in rows:
            callsigns.append(row[0])
        print(*callsigns, sep=", ")
        print()
