from datetime import date, timedelta
from faker import Faker


def generate_transactions(
    customers: list[dict],
    count: int = 1000,
    seed: int = 42
) -> list[dict]:

    fake = Faker()
    Faker.seed(seed)

    transactions = []

    start_date = date(2023, 1, 1)
    end_date = date(2025, 12, 31)

    date_range = (end_date - start_date).days

    for i in range(1, count + 1):

        customer = fake.random_element(customers)

        transaction_date = start_date + timedelta(
            days=fake.random_int(0, date_range)
        )

        transactions.append({
            "transaction_id": f"T{i:06d}",
            "customer_id": customer["customer_id"],
            "transaction_date": transaction_date,

            # Akan dihitung setelah transaction_items dibuat
            "total_amount": 0,
        })

    return transactions