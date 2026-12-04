def bit(a):
    A=''
    while a!=0:
        A=str(a%2)+A
        a=a//2
    return int(A)
a,b=map(int,input().split())
a=str(bit(a))
b=str(bit(b))
cach=0
if len(a)==len(b):
    for i in range(len(a)):
        if a[i]!=b[i]:
            cach+=1
elif len(a)<len(b):
    while len(a)<len(b):
        a='0'+a   
    for i in range(len(a)):
        if a[i]!=b[i]:
            cach+=1
else:
    while len(b)<len(a):
            b='0'+b   
    for i in range(len(a)):
        if a[i]!=b[i]:
            cach+=1
print(cach)            

    



    
