def chu_vi(a,b,c):
    chu_vi=a+b+c
    return chu_vi
def dien_tich(a,b,c):
    p=chu_vi(a,b,c)/2
    dien_tich=((p*(p-a)*(p-b)*(p-c))**0.5)
    return dien_tich
a,b,c=map(int, input().split())
print(f'{chu_vi(a,b,c):.01f}',f'{dien_tich(a,b,c):.03f}',sep=' ')
          

