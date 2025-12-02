import sys


def generate(start, end):
    size = len(start)        
    k = size//2
    if size%2==0:
        x = int(start[:k])
    else:
        x = pow(10, k)
        k+=1
    k = pow(10,k)
    
    s = int(start)
    e = int(end)
    v = x*(k+1)
    while v<s: #3040-9999  => 3030<3040, should start on 3131
        x+=1
        v=x*(k+1)
    while v<=e:
        x+=1
        yield v
        if x == k:
            k*=10
        v = x*(k+1)

l = [l.strip().split(',') for l in sys.stdin][0]
l = [x.split('-') for x in l]

result = 0
for c in l:
    result+=sum(generate(*c))
print(result)
