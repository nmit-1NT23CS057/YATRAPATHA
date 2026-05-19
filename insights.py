
import pandas as pd

df = pd.read_csv("output.csv")

capacity_map = {
    "Tirupati": 80000,
    "Sabarimala": 50000,
    "Vaishno Devi": 40000,
    "Somnath": 20000,
    "Kedarnath": 15000
}

df["capacity"] = df["temple"].map(capacity_map)

# ---------------- FIXED RISK LOGIC ----------------
def get_risk(row):
    ratio = row["total_people"] / row["capacity"]

    if ratio <= 0.6:
        return "Low"
    elif ratio <= 0.85:
        return "Medium"
    elif ratio <= 1.2:
        return "High"
    else:
        return "Critical"

df["risk"] = df.apply(get_risk, axis=1)

# ---------------- OUTPUT ----------------
print(df.head(20))

df.to_csv("final_output.csv", index=False)

print("✅ final_output.csv saved successfully")


""""
import pandas as pd

df = pd.read_csv("output.csv")

capacity_map = {
    "Tirupati": 80000,
    "Sabarimala": 50000,
    "Vaishno Devi": 40000,
    "Somnath": 20000,
    "Kedarnath": 15000
}

df["capacity"] = df["temple"].map(capacity_map)

def get_risk(row):
    if row["total_people"] > row["capacity"]:
        return "Critical"
    elif row["total_people"] > row["capacity"] * 0.85:
        return "High"
    elif row["total_people"] > row["capacity"] * 0.6:
        return "Medium"
    else:
        return "Low"

df["risk"] = df.apply(get_risk, axis=1)

print(df.head(20))

df.to_csv("final_output.csv", index=False)

print("✅ final_output.csv saved")
"""