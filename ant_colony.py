#!/usr/bin/env python3
"""ant_colony - Ant Colony Optimization for TSP."""
import sys, random, math
def aco_tsp(cities, n_ants=20, iterations=100, alpha=1, beta=5, evap=0.5):
    n = len(cities)
    dist = [[math.hypot(cities[i][0]-cities[j][0], cities[i][1]-cities[j][1]) for j in range(n)] for i in range(n)]
    pheromone = [[1.0]*n for _ in range(n)]
    best_tour = None; best_dist = float('inf')
    for it in range(iterations):
        tours = []
        for _ in range(n_ants):
            tour = [random.randint(0, n-1)]; visited = set(tour)
            while len(tour) < n:
                curr = tour[-1]
                probs = []
                for j in range(n):
                    if j not in visited:
                        p = (pheromone[curr][j]**alpha) * ((1/max(dist[curr][j],1e-10))**beta)
                        probs.append((j, p))
                total = sum(p for _,p in probs)
                r = random.uniform(0, total); cum = 0
                for j, p in probs:
                    cum += p
                    if cum >= r: tour.append(j); visited.add(j); break
            tours.append(tour)
        for tour in tours:
            d = sum(dist[tour[i]][tour[(i+1)%n]] for i in range(n))
            if d < best_dist: best_tour=tour[:]; best_dist=d
            for i in range(n):
                pheromone[tour[i]][tour[(i+1)%n]] += 1.0/d
        for i in range(n):
            for j in range(n): pheromone[i][j] *= (1-evap)
        if it%25==0: print(f"Iter {it}: best={best_dist:.2f}")
    return best_tour, best_dist
if __name__=="__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    cities = [(random.uniform(0,100), random.uniform(0,100)) for _ in range(n)]
    tour, dist = aco_tsp(cities)
    print(f"Best tour distance: {dist:.2f}")
