import random
from deap import base, creator, tools, algorithms
from config import NUM_LOCATIONS
from fitness import evalVRP

def setup_toolbox():
    if not hasattr(creator, "FitnessMin"):
        creator.create("FitnessMin", base.Fitness, weights=(-1.0, -1.0))
    if not hasattr(creator, "Individual"):
        creator.create("Individual", list, fitness=creator.FitnessMin)
        
    toolbox = base.Toolbox()
    
    # Attribute generator
    toolbox.register("indices", random.sample, range(NUM_LOCATIONS), NUM_LOCATIONS)
    
    # Structure initializers
    toolbox.register("individual", tools.initIterate, creator.Individual, toolbox.indices)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    
    # Operators
    toolbox.register("evaluate", evalVRP)
    toolbox.register("mate", tools.cxPartialyMatched)
    toolbox.register("mutate", tools.mutShuffleIndexes, indpb=0.05)
    toolbox.register("select", tools.selNSGA2)
    
    return toolbox

def run_evolution(toolbox, ngen=150, mu=200, lambda_=200, cxpb=0.7, mutpb=0.2):
    random.seed(42)
    pop = toolbox.population(n=mu)
    
    hof = tools.ParetoFront()
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", lambda x: (sum(f[0] for f in x)/len(x), sum(f[1] for f in x)/len(x)))
    stats.register("min", lambda x: (min(f[0] for f in x), min(f[1] for f in x)))
    
    pop, logbook = algorithms.eaMuPlusLambda(
        pop, toolbox, mu, lambda_, cxpb, mutpb, ngen, stats=stats, halloffame=hof, verbose=True
    )
    
    # --- TEMPORARY METRICS EXTRACTION ---
    gen0_min_dist, gen0_min_imb = logbook[0]['min']
    gen150_min_dist, gen150_min_imb = logbook[-1]['min']
    dist_imp = ((gen0_min_dist - gen150_min_dist) / gen0_min_dist) * 100
    imb_imp = ((gen0_min_imb - gen150_min_imb) / gen0_min_imb) * 100
    print("\n--- METRICS EXTRACTION ---")
    print(f"Gen 0   -> Best Dist: {gen0_min_dist:.2f}, Best Imb: {gen0_min_imb:.2f}")
    print(f"Gen 150 -> Best Dist: {gen150_min_dist:.2f}, Best Imb: {gen150_min_imb:.2f}")
    print(f"Distance Improvement: {dist_imp:.2f}%")
    print(f"Imbalance Improvement: {imb_imp:.2f}%")
    print("--------------------------\n")
    
    return pop, stats, hof
