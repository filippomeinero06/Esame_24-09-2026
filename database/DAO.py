from database.DB_connect import DBConnect
from model.airline import Airline
from model.airport import Airport
from model.collegamento import Collegamento


class DAO:

    @staticmethod
    def getAllAirports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodi(n_airports):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT a.ID, a.IATA_CODE, a.AIRLINE
                    FROM airlines a, flights f 
                    WHERE a.ID = f.AIRLINE_ID 
                    GROUP BY a.ID 
                    HAVING COUNT(DISTINCT f.ORIGIN_AIRPORT_ID) >= %s """

        cursor.execute(query, (n_airports,))

        for row in cursor:
            result.append(Airline(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_archi():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT f1.AIRLINE_ID AS a_id1, f2.AIRLINE_ID AS a_id2, COUNT(DISTINCT f1.ORIGIN_AIRPORT_ID, f1.DESTINATION_AIRPORT_ID) AS weight
                    FROM flights f1, flights f2
                    WHERE f1.AIRLINE_ID < f2.AIRLINE_ID
                      AND f1.ORIGIN_AIRPORT_ID = f2.ORIGIN_AIRPORT_ID
                      AND f1.DESTINATION_AIRPORT_ID = f2.DESTINATION_AIRPORT_ID
                    GROUP BY f1.AIRLINE_ID, f2.AIRLINE_ID """

        cursor.execute(query)

        for row in cursor:
            result.append(Collegamento(**row))

        cursor.close()
        conn.close()
        return result