# Metaheuristics

Implementations of metaheuristics developed during scientific research and undergraduate thesis (*TCC*) work. Most of the code is in Python, with some components in C++. The applications include the capacitated vehicle routing problem (CVRP), the traveling salesman problem (TSP), the 0/1 knapsack problem, continuous benchmark functions, and the cable-trench problem studied in the thesis (named `pCTPwC` in the code, involving trenches, cables, and servers).

## Repository structure

| Directory | Contents |
| --- | --- |
| `ACO/` | Ant colony optimization for the CVRP, with stopping criteria (maximum iterations, maximum iterations without improvement), benchmark instances from CVRP set A in `FunctionsBenchmark/`, and output files in `output/`. |
| `Bat-Algorithm/` | Bat algorithm and a hybrid variant of it, applied to benchmark functions. |
| `Evolucao-Diferencial/` | Differential evolution (*evolução diferencial*) in C++. |
| `Genetic-Algorithm/` | Genetic algorithms: one for benchmark functions (`Benchmark Functions/`) and versions for the 0/1 knapsack problem (`Knapsack/`, *mochila*) in Python and C++. |
| `Parameter-Control/` | Differential evolution with parameter control strategies (aDE and jDE) and a custom control scheme (`MyControl/`). |
| `Simulated-Annealing/` | Simulated annealing for the TSP (`Traveling-Salesman-Problem/`) and for the CVRP (`vehicle-routing-problem/`), using a split procedure to decode permutations into routes. |
| `TCC/BRKGA/` | Undergraduate thesis code: a biased random-key genetic algorithm (BRKGA) for the cable-trench problem, together with genetic algorithms, simulated annealing, and variable neighborhood search (VNS), plus hybrid variants. Instances are the `pmed` files in `data_base/`. |
| `TCC/SA-BruteForce/` | Simulated annealing and brute-force approaches for the thesis problem, with helper scripts for formatting and collecting instances. |
| `TCC/pCTPwC-Gurobi/` | Mathematical programming model of the thesis problem in Python with Gurobi, with formatted `pmed` instances in `base_formatada/`. |

## Languages and tools

- Python
- C++
- Gurobi (Python API)
- Shell scripts for running experiments
