import sys, math, heapq

n = dict()

for l in sys.stdin:
    a = int(l)
    if a not in n:
        n[a] = 0
    n[a]=n[a]+1
h = []
for k,v in n.items():
    heapq.heappush(h,(v,k))

x = heapq.nsmallest(3,h)
resp = math.prod([k[1] for k in x ])
print(resp)
    
