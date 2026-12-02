from collections import deque
import sys

steps = {}

base = deque(range(1,7))
t = {}

for i,c in enumerate('roygbv'):
    t[c]=i
    base.rotate(1)
    steps[c]=list(base)

programs = [l.strip() for l in sys.stdin]

for program in programs:
    now = 'r'
    result = 0 
    for c in program:
        result+=steps[now][t[c]]
        now=c
    print(result)
