def UCLN(a,b):
    while b!=0:
        a,b=b,a%b
    return(a)
m,n=map(int,input().split())
M=m/UCLN(m,n)
N=n/UCLN(m,n)
print(M,N,sep='/')        