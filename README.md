# Global Logistics Optimizer: Multi-Objective Genetic Algorithm

A high-performance Python application designed to solve complex variations of the Capacitated Vehicle Routing Problem (CVRP). This project leverages evolutionary computation to identify optimal routing strategies that minimize total travel distance while simultaneously ensuring an equitable distribution of workload across the fleet.

## System Architecture

The codebase is engineered with a strict adherence to modularity and separation of concerns, ensuring long-term scalability, maintainability, and ease of testing. The architecture is divided into four primary domains:

*   **`config.py`**: Acts as the centralized configuration registry. It houses all hyper-parameters, spatial environment variables, depot coordinates, and fleet capacity configurations, enabling rapid experimentation without structural code changes.
*   **`fitness.py`**: Encapsulates the core business logic and mathematical evaluation models. It is fully decoupled from the evolutionary state, ensuring deterministic and stateless fitness evaluations.
*   **`evolution.py`**: The orchestration layer for the genetic algorithm. It implements the DEAP (Distributed Evolutionary Algorithms in Python) framework, handling population initialization, genetic operators (mating, mutation), and the multiobjective selection loops.
*   **`main.py`**: The application entry point. It handles component instantiation, triggers the optimization pipeline, processes the resulting Pareto front, and executes the Matplotlib-based data visualization suite.

## Algorithmic Approach

This optimizer eschews simple single-objective models in favor of the **Non-dominated Sorting Genetic Algorithm II (NSGA-II)**. This approach allows the system to tackle the inherent trade-offs in logistics:

1.  **Objective 1 (Distance Minimization):** Reducing the aggregate Euclidean distance traveled by the entire fleet to minimize fuel consumption and operational time.
2.  **Objective 2 (Workload Balancing):** Minimizing the standard deviation (imbalance) of distances across all active vehicles to prevent driver fatigue and uneven vehicle depreciation.

By utilizing NSGA-II, the algorithm maintains a diverse population of solutions and evaluates them based on Pareto dominance. This yields a robust Pareto Front, providing stakeholders with multiple mathematically viable strategies ranging from hyper-efficient (distance-optimized) to highly equitable (balance-optimized).

## Dynamic Route Slicing Decoding

A critical innovation in this implementation is the **Dynamic Route Slicing** decoding method. Traditional naive VRP formulations often force a static, equal-split assignment of nodes to vehicles, which mathematically restricts the search space and leads to sub-optimal routing topologies.

To resolve this, the evaluation function utilizes dynamic array slicing on the raw chromosomal permutation:
*   Instead of dividing $N$ locations equally among $V$ vehicles, the algorithm computes a flexible maximum capacity bound: $\lceil N / V \rceil + 2$.
*   As the genome is decoded sequentially, vehicles are dynamically assigned variable lengths of the remaining locations, bounded only by this flexible capacity constraint.
*   This enables the evolution of asymmetric routes where some vehicles may efficiently service dense clusters while others tackle fewer, spread-out outlier nodes, vastly improving the overall Pareto optimality.

## Getting Started

### Prerequisites
The optimization engine requires Python 3.8+ and relies on specific scientific computing and visualization libraries.

### Installation

1.  Navigate to the project root directory.
2.  Install the required dependencies using `pip`:
    ```bash
    pip install -r requirements.txt
    ```

### Execution

Execute the main module to initiate the evolutionary loop. Upon completion (default 150 generations, population of 200), the system will output the metrics of the best performing individual from the Pareto front and launch a visual map of the resulting topological routes.

```bash
python main.py
```
