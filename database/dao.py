from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stazioni() -> dict[int, Stazione] | None:
        """
        Restituisce un dizionario {id_stazione: oggetto Stazione} con tutte le stazioni del DB.
        """
        cnx = DBConnect.get_connection()
        result = {}

        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT * FROM stazione """
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                    altitudine=row["altitudine"],
                    binari=row["binari"],
                    attiva=bool(row["attiva"])
                )
                result[stazione.id] = stazione
        except Exception as e:
            print(f"Errore durante la query get_all_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_by_year(year: int) -> list[tuple[int, int]] | None:
        """
        Restituisce tutte le coppie (id_stazione1, id_stazione2) delle tratte
        inaugurate entro l'anno passato come parametro (anno <= year).
        """
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                SELECT id_stazione1, id_stazione2
                FROM tratta
                WHERE anno <= %s
            """
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                result.append((row["id_stazione1"], row["id_stazione2"]))
        except Exception as e:
            print(f"Errore durante la query get_tratte_by_year: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


