d,r=map(int,input().split())
for i in range(r):
    for j in range(d):
        if (i==0 or i==r-1) :
            print('*',end='')
        else:
            if j==0 or j==d-1:
                print('*',end='')
            else:
                print(' ',end='')
    print()            
                  
            
