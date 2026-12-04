def tong(a,b):
    tong=a+b
    return tong
def thuong(a,b):
    thuong=a/b
    return thuong
a,b,c=map(int,input().split())
STN=tong(a,tong(b,c))
STH=tong(c,thuong(a,b))
STB=thuong(a,tong(b,c))
print(STN,f'{STH:.02f}',f'{STB:.03f}')