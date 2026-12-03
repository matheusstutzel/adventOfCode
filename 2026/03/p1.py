import sys

def is_tree(m,i,j):
    #print(i,j, m[i][j]=='#', m[i][j])
    return m[i][j] == '#'

def check_square(m, i,j, size):
    #print("checking",i,j,size)
    if is_tree(m,i,j) and is_tree(m,i,j+size) and is_tree(m,i+size, j) and is_tree(m,i+size, j+size):
        return 1
    return 0
    

m = [l.strip() for l in sys.stdin]
s = len(m)

r = 0 
for i in range(s):
    for j in range(s):
        for k in range(1,s-max(j,i)):
            r+=check_square(m,i,j,k)
print(r)
