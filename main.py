#
#  Import LIBRARIES
import psycopg
from psycopg import Connection, Cursor

#  Import FILES
from models.settings import db_settings

#  ______________________
#
#
#


# hostname = 'localhost'
# database = 'demo'
# username = 'postgres'
# pwd = 'admin'
# port = 5432
#  hostname database username password port

conn = cur = None


# Load settings from environment variables
print(f"HOSTNAME: {db_settings.hostname}")
print(f"DB: {db_settings.database}")
print(f"UserName: {db_settings.username}")
print(f"Password: {db_settings.password}")
print(f"POST: {db_settings.port}")

try:
    conn: Connection = psycopg.connect(
        host=db_settings.hostname,
        dbname=db_settings.database,
        user=db_settings.username,
        password=db_settings.password.get_secret_value(),
        port=db_settings.port,
    )

    cur: Cursor = conn.cursor()

    create_script = """ 
        CREATE TABLE IF NOT EXISTS employee (
            id INT PRIMARY KEY,
            name VARCHAR(40) NOT NULL,
            salary INT,
            dept_id VARCHAR(30)
            ) 
    """

    cur.execute(query=create_script)
    conn.commit()


except Exception as error:
    print(error)
finally:
    if cur is not None:
        cur.close()
    if conn is not None:
        conn.close()


#
#  Import LIBRARIES
#  Import FILES
#  ______________________
#
#

#
# def main():
#     print("Hello from psyc-ttfq-y!")


# if __name__ == "__main__":
#     main()
