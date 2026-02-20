liste=[]
for x in range(2,21):
    liste.append(x)

liste2=[]
for x in range(2,21):
    liste2.append(x)

sonuç=1
m=0
while m < len(liste2) :
    n=0
    while n < len(liste2):

        if liste[n] % liste2[m] == 0:
            sonuç=sonuç*liste2[m]
            for x in range(0,len(liste)):
                if liste[x] % liste2[m] == 0:
                    liste[x] = liste[x] / liste2[m]

        else:            
            n+=1
        
    m+=1
    
print(sonuç)   