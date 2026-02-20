b=0
liste=[1,2]
while (liste[len(liste)-1] <= 4000000):
    a=liste[len(liste)-1]+liste[len(liste)-2]
    liste.append(a)
    
    if a%2==0 and a<= 4000000:
        b=b+a
        
liste.remove(a)
print(b+2)
print(liste)