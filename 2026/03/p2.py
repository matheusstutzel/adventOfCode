import sys

def printa(m, s, k, a,b,c,d): #debug
    x = [a,b,c,d]
    print("---")
    print(s,k, x)
    for i in range(len(m)):
        for j in range(len(m)):
            print('#' if (i,j) in x else '.', end =' ')
        print("")
    print("---")

def is_tree(m,i,j):
    return i>=0 and i<len(m) and j>=0 and j<len(m[i]) and m[i][j] == '#'

def rec_check(m,i,j,di,dj, p = []):
    if len(p) == 4:
        return True
    return is_tree(m,i+di, j+dj) and rec_check(m, i+di, j+dj, -dj, di, p + [(i,j)])

def check_square(m, i,j, s):
    if not is_tree(m,i,j):
        return 0
    c = 0
    for k in range(s):
        if rec_check(m,i,j,s-k,k):
            c+=1
    return c
    

m = [l.strip() for l in sys.stdin]
s = len(m)

r = 0 
for i in range(s):
    for j in range(s):
        for k in range(1,s):
            r+=check_square(m,i,j,k)
print(r)
