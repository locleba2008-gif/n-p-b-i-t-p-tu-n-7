def so_nho_nhat(a,b):
    if a-b>0:
        a,b=b,a
        return a
    else:
        return a
a,b,c=map(int, input().split())
gtnn=so_nho_nhat(a,so_nho_nhat(b,c))
print(gtnn)    