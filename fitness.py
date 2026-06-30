import numpy as np
from config import NUM_LOCATIONS, NUM_VEHICLES, DEPOT, LOCATIONS

def evalVRP(individual):
    total_distance = 0
    distances = []
    max_stops = int(np.ceil(NUM_LOCATIONS / NUM_VEHICLES)) + 2 
    
    idx = 0
    for i in range(NUM_VEHICLES):
        if idx >= len(individual):
            vehicle_route = [DEPOT, DEPOT]
        else:
            stops_count = min(max_stops, len(individual) - idx)
            if i == NUM_VEHICLES - 1:
                stops_count = len(individual) - idx
            assigned = individual[idx : idx + stops_count]
            vehicle_route = [DEPOT] + [LOCATIONS[j] for j in assigned] + [DEPOT]
            idx += stops_count
            
        dist = sum(np.linalg.norm(np.array(vehicle_route[k+1]) - np.array(vehicle_route[k])) for k in range(len(vehicle_route)-1))
        total_distance += dist
        distances.append(dist)
        
    return total_distance, np.std(distances)
