#!/usr/bin/env python3
"""Ant Colony Optimization for TSP."""
import sys,random,math
def distance(a,b): return math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)
def aco(cities,n_ants=20,n_iter=100,alpha=1,beta=5,rho=0.5,Q=100):
    n=len(cities);dist=[[distance(cities[i],cities[j]) for j in range(n)] for i in range(n)]
    pheromone=[[1.0]*n for _ in range(n)];best_tour=None;best_len=float('inf')
    for _ in range(n_iter):
        tours=[]
        for _ in range(n_ants):
            tour=[random.randint(0,n-1)];visited=set(tour)
            while len(tour)<n:
                cur=tour[-1];probs=[]
                for j in range(n):
                    if j not in visited:
                        p=pheromone[cur][j]**alpha*(1/dist[cur][j])**beta
                        probs.append((j,p))
                total=sum(p for _,p in probs)
                r=random.random()*total;cum=0
                for j,p in probs:
                    cum+=p
                    if cum>=r: tour.append(j);visited.add(j);break
            tours.append(tour)
        # Update pheromone
        for i in range(n):
            for j in range(n): pheromone[i][j]*=(1-rho)
        for tour in tours:
            length=sum(dist[tour[i]][tour[(i+1)%n]] for i in range(n))
            if length<best_len: best_len=length;best_tour=list(tour)
            deposit=Q/length
            for i in range(n): pheromone[tour[i]][tour[(i+1)%n]]+=deposit
    return best_tour,best_len
def main():
    random.seed(42)
    cities=[(random.uniform(0,100),random.uniform(0,100)) for _ in range(15)]
    tour,length=aco(cities,n_ants=30,n_iter=200)
    print(f"TSP with {len(cities)} cities")
    print(f"Best tour length: {length:.2f}")
    print(f"Tour: {tour}")
if __name__=="__main__": main()
