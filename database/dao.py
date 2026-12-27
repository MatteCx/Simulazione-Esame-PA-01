from database.DB_connect import DBConnect
from model.airport import Airport


class DAO:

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
            airport = Airport(
                id=row["ID"],
                iata_code=row["IATA_CODE"],
                airport=row["AIRPORT"],
                city=row["CITY"],
                state=row["STATE"],
            )
            result.append(airport)
        cursor.close()
        conn.close()
        return result

    # TODO: Implementare le query necessarie per la costruzione del grafo (nodi e archi)
