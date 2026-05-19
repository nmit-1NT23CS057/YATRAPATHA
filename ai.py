import pandas as pd
import time
import os
from groq import Groq

# ✅ Load API key from environment

client = Groq(api_key="******")


# Load processed data
df = pd.read_csv("final_output.csv")

# 🧠 Temple architecture knowledge
temple_layouts = {
    "Tirupati": """
    - Multiple entry gates
    - Vaikuntam queue complex (long corridors)
    - Segmented darshan halls
    - Separate exit tunnels
    - Laddu counter area (crowd hotspot)
    """,

    "Sabarimala": """
    - Single main pathway through forest
    - Narrow steps near sanctum
    - Limited holding space
    - Entry and exit overlap zones
    """,

    "Vaishno Devi": """
    - Long trekking route
    - Battery car route
    - Multiple checkpoints
    - Separate entry and exit tunnels near Bhavan
    """,

    "Somnath": """
    - Open courtyard
    - Wide entry gates
    - Large darshan hall
    """,

    "Kedarnath": """
    - Narrow temple entrance
    - Limited flat terrain
    - Queue buildup near temple gate
    """
}

# 🤖 AI function
def get_ai_suggestion(row):
    layout = temple_layouts.get(row["temple"], "")

    prompt = f"""
    You are a temple crowd management planner.

    Temple: {row['temple']}
    Time Slot: {row['slot']}
    Expected Crowd: {row['total_people']}
    Risk Level: {row['risk']}

    Temple Layout:
    {layout}

    Give specific movement-based instructions:
    - Where to divert crowd
    - How to split queues
    - Which areas to use for holding
    - Entry/exit control strategy

    Give ONLY 3-4 short bullet points.
    No title. No explanation.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        return response.choices[0].message.content

    except Exception as e:
        print("❌ ERROR:", e)
        return "AI service unavailable"


# 🚀 Apply AI logic
suggestions = []

for _, row in df.iterrows():
    if row["risk"] in ["Medium", "High", "Critical"]:
        suggestion = get_ai_suggestion(row)
        time.sleep(0.5)  # avoid rate limits
    else:
        suggestion = "No action needed"

    suggestions.append(suggestion)

# Add results
df["ai_suggestion"] = suggestions

# 🚨 Optional alert column (for dashboard)
df["alert"] = df["risk"].apply(lambda x: "🚨" if x in ["High", "Critical"] else "")

# Sort by risk (Critical first)
risk_order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}
df["risk_order"] = df["risk"].map(risk_order)
df = df.sort_values(by="risk_order")

# Clean up
df.drop(columns=["risk_order"], inplace=True)

# Output
print(df.head(10))

df.to_csv("ai_output.csv", index=False)

print("✅ Architecture-based AI suggestions generated → ai_output.csv")


