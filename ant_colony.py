import argparse, random, math

def distance(a, b):
    return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

def aco_tsp(cities, n_ants=20, n_iters=100, alpha=1, beta=5, evap=0.5, seed=None):
    if seed: random.seed(seed)
    n = len(cities)
    dist = [[distance(cities[i], cities[j]) for j in range(n)] for i in range(n)]
    pheromone = [[1.0]*n for _ in range(n)]
    best_tour, best_len = None, float("inf")
    for it in range(n_iters):
        tours = []
        for _ in range(n_ants):
            visited = [random.randint(0, n-1)]
            while len(visited) < n:
                cur = visited[-1]
                probs = []
                for j in range(n):
                    if j in visited: probs.append(0)
                    else:
                        tau = pheromone[cur][j] ** alpha
                        eta = (1.0 / max(dist[cur][j], 1e-10)) ** beta
                        probs.append(tau * eta)
                total = sum(probs)
                if total == 0: break
                probs = [p/total for p in probs]
                r = random.random()
                cum = 0
                for j, p in enumerate(probs):
                    cum += p
                    if cum >= r: visited.append(j); break
            tour_len = sum(dist[visited[i]][visited[i+1]] for i in range(len(visited)-1))
            tour_len += dist[visited[-1]][visited[0]]
            tours.append((visited, tour_len))
            if tour_len < best_len: best_tour, best_len = visited[:], tour_len
        # Evaporation
        for i in range(n):
            for j in range(n): pheromone[i][j] *= (1 - evap)
        # Deposit
        for tour, tlen in tours:
            deposit = 1.0 / tlen
            for i in range(len(tour)-1):
                pheromone[tour[i]][tour[i+1]] += deposit
                pheromone[tour[i+1]][tour[i]] += deposit
        if it % 20 == 0: print(f"Iter {it:4d}: best={best_len:.2f}")
    return best_tour, best_len

def main():
    p = argparse.ArgumentParser(description="ACO for TSP")
    p.add_argument("-n", "--cities", type=int, default=20)
    p.add_argument("-a", "--ants", type=int, default=20)
    p.add_argument("-i", "--iterations", type=int, default=100)
    p.add_argument("--seed", type=int)
    args = p.parse_args()
    random.seed(args.seed)
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(args.cities)]
    tour, length = aco_tsp(cities, args.ants, args.iterations, seed=args.seed)
    print(f"Best tour length: {length:.2f}")
    print(f"Tour: {tour}")

if __name__ == "__main__":
    main()
