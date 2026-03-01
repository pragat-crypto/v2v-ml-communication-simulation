import random
from simulation.vehicle import Vehicle

class Environment:
    def __init__(self, num_vehicles, road_length):
        self.road_length = road_length
        self.vehicles = []

        # Create vehicles with random positions and speeds
        for i in range(num_vehicles):
            position = random.uniform(0, road_length)
            speed = random.uniform(15, 30)  # m/s (~54–108 km/h)
            vehicle = Vehicle(i, position, speed)
            self.vehicles.append(vehicle)

    def update(self, dt):
        # Update position of all vehicles
        for vehicle in self.vehicles:
            vehicle.move(dt, self.road_length)