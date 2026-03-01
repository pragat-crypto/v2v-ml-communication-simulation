import pandas as pd
from simulation.environment import Environment
from simulation.communication import packet_success

# Simulation Parameters
ROAD_LENGTH = 2000   # meters
NUM_VEHICLES = 30
SIM_TIME = 30        # seconds (keep 30 for first test)
DT = 0.1             # 100 ms

# Initialize Environment
env = Environment(NUM_VEHICLES, ROAD_LENGTH)

dataset = []
time = 0

print("Starting V2V Simulation...")

while time < SIM_TIME:
    env.update(DT)
    vehicles = env.vehicles

    # Communication between every pair of vehicles
    for i in range(len(vehicles)):
        for j in range(len(vehicles)):
            if i != j:
                sender = vehicles[i]
                receiver = vehicles[j]

                success, d, pr = packet_success(sender, receiver)

                dataset.append([
                    d,
                    sender.speed,
                    NUM_VEHICLES,
                    pr,
                    success
                ])

    time += DT

# Convert to DataFrame
df = pd.DataFrame(dataset, columns=[
    "distance",
    "speed",
    "density",
    "signal_power",
    "packet_success"
])

# Save dataset
df.to_csv("ml/dataset.csv", index=False)

print("Simulation Completed!")
print("Total Samples Generated:", len(df))
print(df.head())