import duckdb
from pathlib import Path

def main():
    Path("outputs").mkdir(exist_ok=True)

    con = duckdb.connect("gold_melt_value.duckdb")

    queries = {
        "melt_value_by_karat": "queries/02_melt_value_by_karat.sql",
        "latest_melt_values": "queries/03_latest_melt_values.sql",
        "offer_loss_scenarios": "queries/04_offer_loss_scenarios.sql",
        "market_change_impact": "queries/05_market_change_impact.sql",
        "value_retention_by_karat": "queries/06_value_retention_by_karat.sql",
    }

    for output_name, query_path in queries.items():
        with open(query_path, "r") as file:
            query = file.read().strip().rstrip(";")

        output_path = f"outputs/{output_name}.csv"

        con.execute(f"""
            COPY ({query})
            TO '{output_path}'
            WITH (HEADER, DELIMITER ',');
        """)

        print(f"Exported {output_path}")

    con.close()

if __name__ == "__main__":
    main()