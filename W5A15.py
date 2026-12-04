def is_right_triangle(a, b, c):
    if a+b>c and b+c>a and a+c>b:
        if a**2+b**2==c**2 or a**2+c**2==b**2 or c**2+b**2==a**2:
            return True
        return False
    return False
a,b,c=map(float,input().split())
print(is_right_triangle(a,b,c))