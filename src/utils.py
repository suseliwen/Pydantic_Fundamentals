

from pathlib import Path
import duckdb

DATA_PATH = Path(__file__).parent / "data"

def query_duckdb(sql_code: str, parameters= None):
    with duckdb.connect(DATA_PATH /"movies.duckdb") as conn:        #Context manager - ser till att databasen stängs rätt. duckdb.connect = skapar en länk till databasem.
        cursor = conn.execute(sql_code, parameters=parameters)

        if sql_code.strip().lower().startswith(("select", "from", "desc", "pragma")):
            return cursor.df()
