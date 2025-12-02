import sys

c=0
x = 50
for l in sys.stdin:
    l = l.rstrip()
    d = l[0]
    l = int(l[1:])
    if d == 'L':
        c += ((100-x)%100 + l)//100
        l *= -1
    else:
        c += (x+l)//100
    x = (x+l) %100
print(c)
    
