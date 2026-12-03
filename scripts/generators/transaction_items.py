from faker import Faker


def generate_transaction_items(
    transactions: list[dict],
    products: list[dict],
    min_items: int = 1,
    max_items: int = 5,
    seed: int = 42
) -> list[dict]:

    fake = Faker()
    Faker.seed(seed)

    transaction_items = []

    item_id = 1

    for transaction in transactions:

        item_count = fake.random_int(
            min=min_items,
            max=max_items
        )

        selected_products = fake.random_elements(
            elements=products,
            length=item_count,
            unique=True
        )

        transaction_total = 0

        for product in selected_products:

            quantity = fake.random_int(
                min=1,
                max=5
            )

            price = product["price"]

            amount = quantity * price

            transaction_items.append({
                "transaction_item_id": f"TI{item_id:07d}",
                "transaction_id": transaction["transaction_id"],
                "product_id": product["product_id"],
                "quantity": quantity,
                "price": price,
            })

            transaction_total += amount
            item_id += 1

        transaction["total_amount"] = transaction_total

    return transaction_items