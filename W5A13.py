def gtln(a,b):
    if a-b>0:
        return a
    elif a==b:
        return a
    else:
        return b
a,b=map(int,input().split())
print(gtln(a,b))    