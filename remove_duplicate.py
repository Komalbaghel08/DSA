l = [1,1,2,4,5,5,4,6,7]
def duplicate(n):
    n = set(n)
    n = list(n)
    n.sort()
    return n
ans = (duplicate(l))
print(ans)    