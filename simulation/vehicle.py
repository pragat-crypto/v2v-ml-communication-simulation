class Vehicle:
    def __init__(self, vid, position, speed):
        self.vid = vid
        self.position = position  # meters
        self.speed = speed        # m/s

    def move(self, dt, road_length):
        # Move vehicle
        self.position += self.speed * dt

        # Circular road (loop back if exceeds road length)
        if self.position > road_length:
            self.position -= road_length