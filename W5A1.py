def Max_Of_Two(a,b):
    if a-b>=0:
        gtln=a
    else:
        gtln=b
    return gtln
a,b=map(int,input().split())
print(Max_Of_Two(a,b))        