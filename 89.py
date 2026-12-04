def giai_thua(n):
    tich=1
    for i in range (1,n+1):
        tich*=i
    return tich   

def to_hop(k,n):
    to_hop=giai_thua(n)/(giai_thua(k)*giai_thua(n-k))
    return to_hop

m=int(input())
i=0
tong=0
while i<m:
    n,k=map(int, input().split())
    tong+=to_hop(k,n)
    i+=1   
print(int(tong))    


