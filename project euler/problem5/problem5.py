n=20
end=0

while end==0:
    control=0
    for x in range(1,21):
        if n % x != 0:
            n=n+1
            control=1                       
    if control == 0:
        end=1 
print(n)