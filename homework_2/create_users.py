
import psycopg2
import csv
import secrets

conn = psycopg2.connect(
    dbname="social_network",
    user="postgres",
    password="postgres",
    host="localhost",
    port=5432
)

with conn:
    with conn.cursor() as cur:
        with open(
            "people.v2.csv",
            "r",
            encoding="utf-8-sig",
            errors="replace"
        ) as file:
            reader = csv.reader(file)

            rows = []

            for row in reader:
                full_name, birthdate, city = row

                second_name, first_name = full_name.split(maxsplit=1)

                rows.append((
                    secrets.token_hex(16),
                    first_name,
                    second_name,
                    birthdate,
                    None,
                    city
                ))

                if len(rows) >= 10000:
                    cur.executemany(
                        """
                        INSERT INTO users (
                            password,
                            first_name,
                            second_name,
                            birthdate,
                            biography,
                            city
                        )
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """,
                        rows
                    )
                    rows.clear()

            if rows:
                cur.executemany(
                    """
                    INSERT INTO users (
                        password,
                        first_name,
                        second_name,
                        birthdate,
                        biography,
                        city
                    )
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    rows
                )

conn.close()

print("Импорт завершён!")
