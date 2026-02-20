liste=[2,3]
import math
sayi=5
end=0

while end == 0:
    bolen=2
    kontrol=0
    for x in range(2,math.floor(math.sqrt(sayi))+1):
        if sayi % x == 0:
            kontrol +=1
    if kontrol == 0:
        liste.append(sayi)
        if sayi > 2000000:
            end=1
    sayi+=1

liste.pop(len(liste)-1)
print(sum(liste))
