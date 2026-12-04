def  is_product_divisible_by_10(a, b):
    if a*b%10==0:
        return True
    else:
        return False
a,b=map(int,input().split())
if is_product_divisible_by_10(a,b):
    print('True')
else:
    print('False')        