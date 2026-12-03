from datetime import date, timedelta
from faker import Faker


def generate_marketing_campaigns(
    count: int = 1000,
    seed: int = 42
) -> list[dict]:

    fake = Faker()
    Faker.seed(seed)

    channels = [
        "Email",
        "Social Media",
        "Search",
        "SMS",
        "Push Notification",
        "Affiliate",
        "Display Ads",
    ]

    campaign_names = [
        "New Year Sale",
        "Ramadan Sale",
        "Lebaran Sale",
        "Back to School",
        "Independence Day",
        "Black Friday",
        "Year End Sale",
        "Flash Sale",
        "Weekend Sale",
        "Member Exclusive",
    ]

    campaigns = []

    base_date = date(2020, 1, 1)

    for i in range(1, count + 1):

        start_date = base_date + timedelta(
            days=fake.random_int(0, 2000)
        )

        duration = fake.random_int(3, 30)

        end_date = start_date + timedelta(days=duration)

        campaigns.append({
            "campaign_id": f"CAM{i:06d}",
            "campaign_name": (
                f"{fake.random_element(campaign_names)} {i:06d}"
            ),
            "start_date": start_date,
            "end_date": end_date,
            "channel": fake.random_element(channels),
        })

    return campaigns