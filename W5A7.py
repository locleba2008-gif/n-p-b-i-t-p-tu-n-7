def tru(a,b):
    return f'{a-b:.2f}'
def cong(a,b):
    return f'{a+b:.2f}'
def tich(a,b):
    return f'{a*b:.2f}'
def thuong(a,b):
    return f'{a/b:.2f}'
a,b=map(float,input().split())
print(tru(a,b),cong(a,b),tich(a,b),thuong(a,b))