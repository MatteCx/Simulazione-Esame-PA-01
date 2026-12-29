from database.DB_connect import DBConnect
from model.airline import Airline
from model.airport import Airport


class DAO:

    @staticmethod
    def get_all_airlines():
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT ID, IATA_CODE, AIRLINE
                FROM airlines
                ORDER BY AIRLINE ASC
                """
        cursor.execute(query)
        for row in cursor:
            result.append(
                Airline(
                    id=row["ID"],
                    iata_code=row["IATA_CODE"],
                    airline=row["AIRLINE"],
                )
            )
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()
        if conn is None:
            return []
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT ID, IATA_CODE, AIRPORT, CITY, STATE
                FROM airports
                ORDER BY IATA_CODE ASC
                """
        cursor.execute(query)
        for row in cursor:
            result.append(
                Airport(
                    id=row["ID"],
                    iata_code=row["IATA_CODE"],
                    airport=row["AIRPORT"],
                    city=row["CITY"],
                    state=row["STATE"],
                )
            )
        cursor.close()
        conn.close()
        return result

    # TODO: Implementare la query per ottenere le tratte orientate della compagnia con DISTANCE >= min_distance
