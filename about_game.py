import sqlite3

def get_all_games():

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, name, releaseYear
            FROM Game
            ORDER BY id;
        """)

        return cursor.fetchall()
    
def get_games_with_genres():

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT Game.name, Genre.name
            FROM Game
            join genreingame on game.id = genreingame.gameId
            join genre on genre.id = genreingame.genreId 
            ORDER BY game.name, genre.name;
        """)     
     
        return cursor.fetchall()


def search_games(keyword):

    with sqlite3.connect("db/TopGamesDB.db") as connection:
        cursor = connection.cursor()

        keyword_lower = keyword.lower()
        cursor.execute("""
            SELECT id, name, releaseYear
            FROM Game
            WHERE LOWER(name) LIKE ?
            ORDER BY name;
        """, (f"%{keyword_lower}%",))

    return cursor.fetchall()


games = search_games("witch")

for game in games:
    print(game)