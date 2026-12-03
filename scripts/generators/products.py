from decimal import Decimal
from faker import Faker


def generate_products(count: int = 1000, seed: int = 42) -> list[dict]:
    fake = Faker()
    Faker.seed(seed)

    categories = [
        "Electronics",
        "Fashion",
        "Home",
        "Beauty",
        "Sports",
        "Grocery",
        "Automotive",
        "Books",
        "Toys",
        "Health",
    ]

    products = []

    for i in range(1, count + 1):

        price = Decimal(
            fake.random_int(
                min=10_000,
                max=5_000_000
            )
        )

        products.append({
            "product_id": f"P{i:06d}",
            "product_name": f"{fake.random_element(categories)} Product {i:06d}",
            "category": fake.random_element(categories),
            "price": price,
        })

    return products