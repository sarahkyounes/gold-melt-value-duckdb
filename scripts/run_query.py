import duckdb

def main():
    con = duckdb.connect("gold_melt_value.duckdb")

    with open("queries/02_melt_value_by_karat.sql", "r") as file:
        query = file.read()

    result = con.execute(query).fetchdf()

    print(result.head(20))

    con.close()

if __name__ == "__main__":
    main()