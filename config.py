import random

NUM_LOCATIONS = 20
NUM_VEHICLES = 4
DEPOT = (50, 50)

# Generate a list of 20 random (x, y) locations between 0 and 100
LOCATIONS = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(NUM_LOCATIONS)]
