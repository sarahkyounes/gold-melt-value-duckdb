import duckdb

def main():
    con = duckdb.connect("gold_melt_value.duckdb")

    with open("queries/01_create_tables.sql", "r") as file:
        sql = file.read()

    con.execute(sql)

    tables = con.execute("SHOW TABLES").fetchall()

    print("DuckDB database created: gold_melt_value.duckdb")
    print("Tables created:")
    for table in tables:
        print("-", table[0])

    con.close()

if __name__ == "__main__":
    main()