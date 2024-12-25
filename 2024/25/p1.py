import sys
def compat(a,b):
    if len(a)!=len(b):
        return False
    for i in range(len(a)):
        if a[i]+b[i]>7:
            return False
    return True   
def convert(mat):
    r = [0 for _ in range(len(mat[0]))]
    for i in range(len(mat)):
        for j in range(len(r)):
            if mat[i][j]=='#':
                r[j]+=1
    return r, mat[0].find('#')>=0
tmp = []
k = []
l = []
for i in sys.stdin:
    if len(i.strip())==0:
        v,isl = convert(tmp)
        if isl:
            l.append(v)
        else:
            k.append(v)
        tmp.clear()
    else:
        tmp.append(i.strip())
v,isl = convert(tmp)
if isl:
    l.append(v)
else:
    k.append(v)

resp = 0 
for i in k:
    for j in l:
        if compat(i,j):
            resp+=1
print(resp)
