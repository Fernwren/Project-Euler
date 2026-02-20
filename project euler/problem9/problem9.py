import math
a=1
b=2
end=0
while end==0:
    while a < b:
        c=math.sqrt(a*a+b*b)
        if a+b+c==1000:
            end=1
            print(a*b*c)
            break
        else:
           a=a+1
    b=b+1
    a=1


            