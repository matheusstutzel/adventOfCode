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
    print(program)
    now = 'r'
    result = 0 
    order = 'rvbgyo'
    for c in order:
        if c not in program:
            continue
        result+=(steps[now][t[c]]) + (6*(program.count(c)-1))
        now=c
    print(result)

