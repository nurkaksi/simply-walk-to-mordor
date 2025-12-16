import pandas as pd
import matplotlib.pyplot as plt
from checkpoints import CHECKPOINTS

# Lue data
df = pd.read_csv("data/log.csv")

# Laske kumulatiiviset kilometrit
totals = df.groupby("person")["km"].sum()

# Piirrä perusviiva
plt.figure(figsize=(10, 2))
plt.hlines(1, 0, CHECKPOINTS[-1][0])

# Checkpointit
for km, name in CHECKPOINTS:
    plt.vlines(km, 0.9, 1.1)
    plt.text(km, 1.15, name, rotation=45, ha="right", fontsize=8)

# Kilpailijat
y_positions = {
    "Sara": 1.05,
    "Puoliso": 0.95,
}

for person, km in totals.items():
    plt.plot(km, y_positions[person], "o", markersize=10)
    plt.text(km + 10, y_positions[person], f"{person} ({km:.1f} km)", va="center")

plt.yticks([])
plt.xlabel("Kilometrit Hobbitonista")
plt.title("Matka Konnusta Mordoriin")

plt.tight_layout()
plt.show()
