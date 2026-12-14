from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_artists_album():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT al.artist_id as id, ar.name as name,  count(*) as num_album
                    FROM album al, artist ar
                    WHERE al.artist_id = ar.id 
                    GROUP BY al.artist_id, ar.name 
                    """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'], num_album=row['num_album'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artist_genres():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                            SELECT a.artist_id as artist_id , g.id as genre_id
                            FROM track t, album a, genre g
                            WHERE t.album_id = a.id and t.genre_id = g.id 
                            GROUP BY a.artist_id ,g.id 
                            """
        cursor.execute(query)
        for row in cursor:
            result.append(row)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artist_songs():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                                    SELECT a.artist_id as artist_id, MAX(t.milliseconds) as durata_massima
                                    FROM track t, album a
                                    WHERE t.album_id = a.id
                                    GROUP BY a.artist_id
                                    """
        cursor.execute(query)
        for row in cursor:
            result.append(row)
        cursor.close()
        conn.close()
        return result
