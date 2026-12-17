import psycopg2
import requests
import time

import Nominathim_API
import OpenSky_API
import DBInsert
import DBmanager
from config import DB_config, NOMINATIM_DELAY


def main():
    try:
        connection = psycopg2.connect(DB_config)
        cursor = connection.cursor()
    except psycopg2.OperationalError:
        print("Ошибка подключения к базе данных")
        exit()
    else:
        DBInsert.update_db(cursor)
    countries = ["Германия", "Украина", "Польша", "Испания"]
    print(f"Учёт информации будет вестись по 4 странам: ", end="")
    for country in countries:
        print(country, end=" ")
    print("\n________________________________________________________________________")

    for country in countries:
        try:
            geo = Nominathim_API.get_country_geo(country)
            print(f"Получена информация о стране {country}:\n"
                  f"Широта центра - {geo["latitude_centre"]} Долгота центра - {geo["longtitude_centre"]}\n"
                  f"Мин. широта - {geo["bbox_min_lat"]} Макс. широта - {geo["bbox_max_lat"]}\n"
                  f"Мин. долгота - {geo["bbox_min_lon"]} Макс. долгота - {geo["bbox_max_lon"]}\n")
        except ConnectionResetError:
            print("Ошибка подключения к сайту\n")
            exit()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка запроса геолокации для страны {country}: {e}\n")
            continue
        else:
            DBInsert.save_country(cursor, geo)
            country_id = cursor.fetchone()[0]

        try:
            flights = OpenSky_API.get_flights_in_country(geo["bbox_min_lat"], geo["bbox_min_lon"],
                                                         geo["bbox_max_lat"], geo["bbox_max_lon"])
            print(f"Так же получена информация о {len(flights)} рейсах в её воздушном пространстве\n"
                  f"________________________________________________________________________")
        except ConnectionResetError:
            print("Ошибка подключения к сайту\n")
            exit()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка запроса данных о воздушных судах для {country}: {e}\n")
            continue
        else:
            DBInsert.save_flight(cursor, flights, country_id)
            connection.commit()

        time.sleep(NOMINATIM_DELAY)

    print("Все данные сохранены в базу данных\n"
          "________________________________________________________________________")

    while True:
        command = input("Можете выбрать команду для получения данных из базы:\n\n"
                        "0 - Закончить\n"         
                        "1 - Вывести страны и кол-во самолётов в их воздушном пространстве\n"
                        "2 - Вывести все воздушные суда\n"
                        "3 - Вывести среднюю скорость самолетов\n"
                        "4 - Вывести все воздушные суда со скоростью выше средней\n"
                        "5 - Вывести все воздушные суда с введёнными вами символами\n\n"
                        "Поле ввода: ")
        print()
        if command not in DBmanager.commands:
            print("Команда не распознана\n")
        elif command == "0":
            cursor.close()
            connection.close()
            print("Программа завершена\n"
                  "________________________________________________________________________\n")
            break
        elif command == "1":
            DBmanager.get_countries_and_aeroplanes_count(cursor)
        elif command == "2":
            DBmanager.get_all_aeroplanes(cursor)
        elif command == "3":
            DBmanager.get_avg_speed(cursor)
        elif command == "4":
            DBmanager.get_aeroplanes_with_higher_speed(cursor)
        elif command == "5":
            DBmanager.get_aeroplanes_with_keyword(cursor)

if __name__ == "__main__":
    main()
