k,x=map(int,input().split())
i=1
F=0
while i<=k:
    ai,ni=map(int,input().split())
    F+=ai*x**ni
    i+=1
print(F)    
