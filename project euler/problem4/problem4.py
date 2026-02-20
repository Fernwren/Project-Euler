f=999
a=str(f)
a=a+a[2]+a[1]+a[0]
a=int(a)

end=0

while end==0:
    b=100
    while b<1000:
        if a%b==0:
            bölüm=a/b
            if bölüm < 1000:
                end=1
                print(a)                
                break
            else:
                b=b+1
        else:
            b=b+1             
    f=f-1
    a=str(f)
    a=a + a[2] + a[1] + a[0]
    a=int(a)            