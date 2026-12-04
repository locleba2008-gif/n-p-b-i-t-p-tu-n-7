def vi_tri(a,k):
    for i in range(len(a)):
        if i==k:
            return i
    return -1
a=list(map(int,input().split()))
k=int(input())
print(vi_tri(a,k))    