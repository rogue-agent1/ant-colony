#!/usr/bin/env python3
"""ant_colony - Ant Colony Optimization for Traveling Salesman Problem."""
import argparse, random, math, json

def distance(c1, c2): return math.sqrt((c1[0]-c2[0])**2 + (c1[1]-c2[1])**2)

def aco_tsp(cities, n_ants=20, iterations=100, alpha=1.0, beta=2.0, evap=0.5):
    n = len(cities)
    dist = [[distance(cities[i], cities[j]) for j in range(n)] for i in range(n)]
    pheromone = [[1.0/n]*n for _ in range(n)]
    best_tour, best_length = None, float('inf')
    for it in range(iterations):
        tours = []
        for _ in range(n_ants):
            tour = [random.randint(0, n-1)]
            while len(tour) < n:
                current = tour[-1]
                probs = []
                for j in range(n):
                    if j in tour: probs.append(0)
                    else:
                        tau = pheromone[current][j] ** alpha
                        eta = (1.0 / max(dist[current][j], 1e-10)) ** beta
                        probs.append(tau * eta)
                total = sum(probs)
                if total == 0: 
                    remaining = [j for j in range(n) if j not in tour]
                    tour.append(random.choice(remaining)); continue
                r = random.uniform(0, total)
                cumsum = 0
                for j in range(n):
                    cumsum += probs[j]
                    if cumsum >= r: tour.append(j); break
            length = sum(dist[tour[i]][tour[(i+1)%n]] for i in range(n))
            tours.append((tour, length))
            if length < best_length: best_tour, best_length = tour, length
        # Evaporate
        for i in range(n):
            for j in range(n): pheromone[i][j] *= (1 - evap)
        # Deposit
        for tour, length in tours:
            deposit = 1.0 / length
            for i in range(n):
                pheromone[tour[i]][tour[(i+1)%n]] += deposit
        if it % (iterations//5) == 0:
            print(f"Iter {it:4d}: best={best_length:.2f}")
    return best_tour, best_length

def main():
    p = argparse.ArgumentParser(description="Ant Colony Optimization TSP")
    p.add_argument("-n", "--cities", type=int, default=20)
    p.add_argument("-a", "--ants", type=int, default=20)
    p.add_argument("-i", "--iterations", type=int, default=100)
    args = p.parse_args()
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(args.cities)]
    tour, length = aco_tsp(cities, args.ants, args.iterations)
    print(f"\nBest tour length: {length:.2f}")
    print(f"Tour: {' -> '.join(map(str, tour))}")

if __name__ == "__main__":
    main()
