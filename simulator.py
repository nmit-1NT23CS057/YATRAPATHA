import pandas as pd
import random
from datetime import datetime, timedelta

temples = ["Tirupati", "Sabarimala", "Vaishno Devi", "Somnath", "Kedarnath"]

# 🔥 realistic slot distribution
slot_weights = {
    "Morning": 0.5,
    "Afternoon": 0.3,
    "Evening": 0.2
}

booking_types = ["Online", "Offline", "VIP"]

# 🎯 temple popularity (NOT fixed target, just bias)
temple_popularity = {
    "Tirupati": 1.3,
    "Sabarimala": 1.2,
    "Vaishno Devi": 1.1,
    "Somnath": 0.9,
    "Kedarnath": 0.8
}

data = []
ticket_id = 0

# 🔥 total tickets random range (NOT fixed)
for _ in range(random.randint(60000, 90000)):

    temple = random.choices(
        list(temple_popularity.keys()),
        weights=list(temple_popularity.values())
    )[0]

    visit_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))
    booking_time = visit_date - timedelta(days=random.randint(1, 10))

    slot = random.choices(
        list(slot_weights.keys()),
        weights=list(slot_weights.values())
    )[0]

    # 🔥 realistic crowd per ticket (varies a lot)
    base = random.randint(1, 8)

    # temple multiplier adds realism
    multiplier = temple_popularity[temple]

    people_count = int(base * multiplier * random.randint(1, 35))

    # add randomness spikes (crowd rush simulation)
    if random.random() < 0.05:   # 5% chance peak rush
        people_count *= random.randint(3, 8)

    data.append({
        "ticket_id": f"TKT{ticket_id}",
        "temple": temple,
        "booking_time": booking_time.strftime("%Y-%m-%d %H:%M:%S"),
        "visit_date": visit_date.strftime("%Y-%m-%d"),
        "slot": slot,
        "people_count": people_count,
        "booking_type": random.choice(booking_types)
    })

    ticket_id += 1

df = pd.DataFrame(data)
df.to_csv("ticket_data.csv", index=False)

print("✅ Fully random realistic ticket data generated")

print("\n📊 Temple-wise crowd:")
print(df.groupby("temple")["people_count"].sum())

print("\n📊 Slot-wise crowd:")
print(df.groupby("slot")["people_count"].sum())

print("\n🔥 Total people:", df["people_count"].sum())