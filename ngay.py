def nam_nhuan(n):
    if n%400==0 or (n%4==0 and n%100!=0):
        return True
    else:
        return False
a,b,c=map(int,input().split())
ngay=0
if a<=0 or b<=0 or c<=0 or a>31 or b>12 or (b in [4,6,9,11] and a>30) or (b==2 and nam_nhuan(c) and a>29) or (b==2 and not nam_nhuan(c) and a>28):
    print('nhap khong hop le')
else:
    for i in range(1,c):
        if nam_nhuan(i):
            ngay+=366
        else:
            ngay+=365
    if nam_nhuan(c):
        ds=[31,29,31,30,31,30,31,31,30,31,30,31]
        for i in range(b-1):
            ngay+=ds[i]
        ngay+=a
    else:
        ds=[31,28,31,30,31,30,31,31,30,31,30,31]
        for i in range(b-1):
            ngay+=ds[i]
        ngay+=a
    print(ngay-1)    

   

