n=600851475143
m=2

while n>1:
    if n%m==0:
        n=n/m
    else:
        m=m+1

print(m)