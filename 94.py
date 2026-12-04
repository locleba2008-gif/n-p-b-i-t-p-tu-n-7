# hàm lồng 
def UCLN(a,b):
    while b!=0:
        a,b=b,a%b
    return a
def tong(a,b,c,d):
    tu_so=a*d+b*c
    mau_so=b*d
    Tu_so=int(tu_so/UCLN(tu_so,mau_so))
    Mau_so=int(mau_so/UCLN(tu_so,mau_so))
    if Tu_so-Mau_so>0:
        phan_nguyen=int(Tu_so//Mau_so)
        Tu_so_chuan=Tu_so-phan_nguyen*Mau_so
        return f'{phan_nguyen},{Tu_so_chuan}/{Mau_so}'
    else:
        return f'{Tu_so}/{Mau_so}'
def hieu(a,b,c,d):
    tu_so=a*d-b*c    
    mau_so=b*d
    Tu_so=int(tu_so/UCLN(tu_so,mau_so))
    Mau_so=int(mau_so/UCLN(tu_so,mau_so))
    if Tu_so-Mau_so>0:
        phan_nguyen=int(Tu_so//Mau_so)
        Tu_so_chuan=Tu_so-phan_nguyen*Mau_so
        return f'{phan_nguyen},{Tu_so_chuan}/{Mau_so}'
    else:
        return f'{Tu_so}/{Mau_so}'
def tich(a,b,c,d):
    tu_so=a*c
    mau_so=b*d
    Tu_so=int(tu_so/UCLN(tu_so,mau_so))
    Mau_so=int(mau_so/UCLN(tu_so,mau_so))
    if Tu_so-Mau_so>0:
        phan_nguyen=int(Tu_so//Mau_so)
        Tu_so_chuan=Tu_so-phan_nguyen*Mau_so
        return f'{phan_nguyen},{Tu_so_chuan}/{Mau_so}'
    else:
            return f'{Tu_so}/{Mau_so}'
def thuong(a,b,c,d):
    tu_so=a*d
    mau_so=b*c
    Tu_so=int(tu_so/UCLN(tu_so,mau_so))
    Mau_so=int(mau_so/UCLN(tu_so,mau_so))
    if Tu_so-Mau_so>0:
        phan_nguyen=int(Tu_so//Mau_so)
        Tu_so_chuan=Tu_so-phan_nguyen*Mau_so
        return f'{phan_nguyen},{Tu_so_chuan}/{Mau_so}'
    else:
        return f'{Tu_so}/{Mau_so}'
#nhập và chạy 
a,b=map(int,input().split())
c,d=map(int,input().split())
print(tong(a,b,c,d))
print(hieu(a,b,c,d))
print(tich(a,b,c,d))
print(thuong(a,b,c,d))

    

