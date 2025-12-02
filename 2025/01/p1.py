import sys

c=0
x = 50
for l in sys.stdin:
    l = l.rstrip()
    d = l[0]
    l = int(l[1:])
    if d == 'L':
        l*=-1
    x = (x+l)%100
    if x == 0:
        c+=1
print(c)
    
