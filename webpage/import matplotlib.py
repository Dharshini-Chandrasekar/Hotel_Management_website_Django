import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

sns.set_theme(style="whitegrid")

# -------- Post-harvest loss --------
stages = ["Harvesting", "Collection", "Sorting/Grading", "Storage"]
loss_tonnes = [2.59e6, 2.14e6, 1.41e6, 3.08e6]  # Tonnes
loss_value = [5180, 4280, 2820, 6160]  # Crore INR

fig, ax1 = plt.subplots(figsize=(10,6))
colors = sns.color_palette("flare", len(stages))

bars = ax1.bar(stages, loss_tonnes, color=colors, edgecolor="black")
ax1.set_ylabel("Loss (Tonnes)", fontsize=12)

# Annotate bars
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x()+bar.get_width()/2, height, f"{height/1e6:.2f}M",
             ha='center', va='bottom', fontsize=9, fontweight="bold")

ax2 = ax1.twinx()
ax2.plot(stages, loss_value, color="darkgreen", marker="o", linewidth=3)
ax2.set_ylabel("Loss Value (₹ Crore)", fontsize=12, color="darkgreen")

plt.title("🌰 Onion Post-harvest Loss by Stage (India 2023-24)", fontsize=14, weight="bold")
plt.show()


# -------- Top states --------
states = ["Maharashtra", "Madhya Pradesh", "Gujarat", "Karnataka", "Rajasthan",
          "Bihar", "West Bengal", "Uttar Pradesh", "Haryana", "Andhra Pradesh"]
production = [8602, 4166, 2057, 1638, 1631, 1388, 857, 577, 541, 513]

fig, ax = plt.subplots(figsize=(12,7))
colors = sns.color_palette("crest", len(states))
bars = ax.bar(states, production, color=colors, edgecolor="black")

ax.set_ylabel("Production ('000 tonnes)")
ax.set_title("🌱 Top Onion Producing States in India (2023-24)", fontsize=14, weight="bold")
plt.xticks(rotation=30, ha="right")

# Highlight top 3
for i, bar in enumerate(bars[:3]):
    bar.set_facecolor(["gold", "silver", "brown"][i])

# Add labels
for bar in bars:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height(), f"{bar.get_height():,.0f}",
            ha="center", va="bottom", fontsize=9, fontweight="bold")

plt.show()
