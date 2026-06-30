import numpy as np
import matplotlib.pyplot as plt
from deap import tools
import config
from fitness import evalVRP
from evolution import setup_toolbox, run_evolution

def plot_routes(individual):
    max_stops = int(np.ceil(config.NUM_LOCATIONS / config.NUM_VEHICLES)) + 2 
    idx = 0
    
    plt.figure(figsize=(10, 8))
    
    # Plot Depot
    plt.plot(config.DEPOT[0], config.DEPOT[1], 'rs', markersize=10, label='Depot')
    
    # Plot Locations
    locs = np.array(config.LOCATIONS)
    plt.plot(locs[:, 0], locs[:, 1], 'bo', markersize=5, label='Locations')
    
    # Colors for vehicles
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']
    
    for i in range(config.NUM_VEHICLES):
        if idx >= len(individual):
            vehicle_route = [config.DEPOT, config.DEPOT]
        else:
            stops_count = min(max_stops, len(individual) - idx)
            if i == config.NUM_VEHICLES - 1:
                stops_count = len(individual) - idx
            assigned = individual[idx : idx + stops_count]
            vehicle_route = [config.DEPOT] + [config.LOCATIONS[j] for j in assigned] + [config.DEPOT]
            idx += stops_count
            
        route_array = np.array(vehicle_route)
        plt.plot(route_array[:, 0], route_array[:, 1], '-', color=colors[i % len(colors)], linewidth=2, label=f'Vehicle {i+1}')
        
    plt.title('CVRP Routes')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    print(f"Starting CVRP Optimizer with {config.NUM_VEHICLES} vehicles and {config.NUM_LOCATIONS} locations.")
    
    toolbox = setup_toolbox()
    
    print("Running evolution...")
    # Run for 150 generations with a population of 200
    pop, stats, hof = run_evolution(toolbox, ngen=150, mu=200, lambda_=200, cxpb=0.7, mutpb=0.2)
    
    # Extract the best individual from the Pareto Front
    best_ind = hof[0]
    fitness_metrics = evalVRP(best_ind)
    
    print("\nBest Individual Found:")
    print("Route Indices:", best_ind)
    print(f"Total Distance: {fitness_metrics[0]:.2f}")
    print(f"Route Imbalance (Std Dev): {fitness_metrics[1]:.2f}")
    
    print("\nPlotting the final map...")
    plot_routes(best_ind)

if __name__ == "__main__":
    main()
