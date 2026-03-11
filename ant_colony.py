#!/usr/bin/env python3
"""Ant colony optimization for TSP."""
import sys, random, math
random.seed(42)
n=int(sys.argv[1]) if len(sys.argv)>1 else 8
cities=[(random.uniform(0,100),random.uniform(0,100)) for _ in range(n)]
dist=lambda a,b:math.hypot(cities[a][0]-cities[b][0],cities[a][1]-cities[b][1])
pher=[[1.0]*n for _ in range(n)]
best_tour,best_len=None,float('inf')
for iteration in range(50):
    tours=[]
    for _ in range(20):
        tour=[0]; visited={0}
        for _ in range(n-1):
            cur=tour[-1]; probs=[]
            for j in range(n):
                if j not in visited: probs.append((j,pher[cur][j]**2/(dist(cur,j)+0.1)**3))
            total=sum(p for _,p in probs)
            r=random.uniform(0,total); s=0
            for j,p in probs:
                s+=p
                if s>=r: tour.append(j); visited.add(j); break
        length=sum(dist(tour[i],tour[i+1]) for i in range(n-1))+dist(tour[-1],tour[0])
        tours.append((tour,length))
        if length<best_len: best_tour,best_len=tour,length
    for i in range(n):
        for j in range(n): pher[i][j]*=0.7
    for tour,length in tours:
        d=1.0/length
        for i in range(n): pher[tour[i]][tour[(i+1)%n]]+=d
    if iteration%10==0: print(f"Iter {iteration}: best={best_len:.2f}")
print(f"\nBest tour: {best_tour} (length: {best_len:.2f})")
