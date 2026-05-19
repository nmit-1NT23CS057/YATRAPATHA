import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

# ---------------- LOAD DATA ----------------
df = pd.read_csv("ticket_data.csv")

# ---------------- ENCODING ----------------
le_temple = LabelEncoder()
le_slot = LabelEncoder()
le_booking = LabelEncoder()

df["temple_enc"] = le_temple.fit_transform(df["temple"])
df["slot_enc"] = le_slot.fit_transform(df["slot"])
df["booking_enc"] = le_booking.fit_transform(df["booking_type"])

# ---------------- TRAIN TARGET (RULE LABEL FOR TRAINING ONLY) ----------------
def risk_label(x):
    if x < 5000:
        return "Low"
    elif x < 20000:
        return "Medium"
    elif x < 50000:
        return "High"
    else:
        return "Critical"

df["risk_ml_target"] = df["people_count"].apply(risk_label)

# ---------------- FEATURES ----------------
X = df[["temple_enc", "slot_enc", "booking_enc", "people_count"]]
y = df["risk_ml_target"]

# ---------------- MODEL ----------------
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# ---------------- PREDICTION ----------------
df["risk_ml"] = model.predict(X)

# ---------------- SAVE OUTPUT ----------------
df.to_csv("ml_output.csv", index=False)

print("✅ ML model trained and predictions saved → ml_output.csv")