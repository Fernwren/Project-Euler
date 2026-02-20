triangle_number=1
add=2
loopcontrol=0
import math

while loopcontrol == 0:
    divisors=0
    for i in range(1,math.isqrt(triangle_number)+1):
        if triangle_number % i == 0 and i != math.isqrt(triangle_number):
            divisors+=2
        elif triangle_number % i == 0 and i == math.isqrt(triangle_number):
            divisors+=1
    if divisors >= 500:
        loopcontrol=1
    else:
        triangle_number=triangle_number+add
        add+=1

print(triangle_number)



