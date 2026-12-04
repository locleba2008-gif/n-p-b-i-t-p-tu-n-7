def  divide_with_remainder(dividend, divisor):
    for r in range(-divisor+1,divisor):
        q=(dividend-r)//divisor
        if dividend==divisor*q+r:
            return (q,r)
a,b=map(int,input().split())
print(divide_with_remainder(a,b))            

    