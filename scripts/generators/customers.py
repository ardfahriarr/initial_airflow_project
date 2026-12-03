from datetime import date, timedelta
from faker import Faker


def generate_customers(count: int = 1000, seed: int = 42) -> list[dict]:
    fake = Faker("id_ID")
    Faker.seed(seed)

    cities = [
        "Jakarta",
        "Bandung",
        "Surabaya",
        "Semarang",
        "Yogyakarta",
        "Medan",
        "Makassar",
        "Denpasar",
        "Bekasi",
        "Tangerang",
    ]

    customers = []

    start_date = date(2020, 1, 1)
    end_date = date(2025, 12, 31)
    date_range = (end_date - start_date).days

    for i in range(1, count + 1):
        signup_date = start_date + timedelta(
            days=fake.random_int(0, date_range)
        )

        customers.append({
            "customer_id": f"C{i:06d}",
            "name": fake.name(),
            "email": f"customer{i:06d}@example.com",
            "city": fake.random_element(cities),
            "signup_date": signup_date,
        })

    return customers