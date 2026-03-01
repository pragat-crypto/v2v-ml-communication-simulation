import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset.csv")

# create distance bins
df["distance_bin"] = pd.cut(df["distance"], bins=40)

# Calculate PDR per distance bin
pdr_by_distance = df.groupby("distance_bin")["packet_success"].mean()

plt.figure()
pdr_by_distance.plot()
plt.xlabel("Distance Bins")
plt.ylabel("Packet Delivery Ratio (PDR)")
plt.title("PDR vs Distance in V2V Communication")
plt.xticks(rotation=45)
plt.show()

# Overall PDR
overall_pdr = df["packet_success"].mean() * 100
print("Overall Packet Delivery Ratio (PDR):", overall_pdr, "%")