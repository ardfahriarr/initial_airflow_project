import csv
from pathlib import Path

from scripts.generators.customers import generate_customers
from scripts.generators.products import generate_products
from scripts.generators.transactions import generate_transactions
from scripts.generators.transaction_items import generate_transaction_items
from scripts.generators.marketing_campaigns import generate_marketing_campaigns


OUTPUT_DIR = Path("data/sample")
ROW_COUNT = 1000
SEED = 42


def write_csv(
    filename: str,
    rows: list[dict]
):
    if not rows:
        return

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    filepath = OUTPUT_DIR / filename

    with filepath.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {filepath} ({len(rows)} rows)")


def main():

    print("Generating synthetic dataset...")

    # 1. Master data
    customers = generate_customers(
        count=ROW_COUNT,
        seed=SEED
    )

    products = generate_products(
        count=ROW_COUNT,
        seed=SEED
    )

    campaigns = generate_marketing_campaigns(
        count=ROW_COUNT,
        seed=SEED
    )

    # 2. Transaction header
    transactions = generate_transactions(
        customers=customers,
        count=ROW_COUNT,
        seed=SEED
    )

    # 3. Transaction details
    transaction_items = generate_transaction_items(
        transactions=transactions,
        products=products,
        seed=SEED
    )

    # 4. Write source files
    write_csv(
        "customers.csv",
        customers
    )

    write_csv(
        "products.csv",
        products
    )

    write_csv(
        "transactions.csv",
        transactions
    )

    write_csv(
        "transaction_items.csv",
        transaction_items
    )

    write_csv(
        "marketing_campaigns.csv",
        campaigns
    )

    print("Data generation completed.")


if __name__ == "__main__":
    main()