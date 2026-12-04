def compute(a, b, op):
    if op=='+':
        return int(a)+int(b)
    elif op=='-':
        return int(a)-int(b)
    elif op=='*':
        return int(a)*int(b)
    elif op=='/':
        return int(a)/int(b)
a,b,op=map(str,input().split())
print(compute(a,b,op))    