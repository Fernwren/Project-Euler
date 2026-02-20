liste=[]
end=0
n=3

while end == 0:  
    m=2
    while n>=m:    
        if n % m == 0:
            if n == m:
                m=n+1
            else:
                n=n+1
                m=2        
        else:
            m+=1
            
    liste.append(n)
    if len(liste) == 10000:
        end=1
    n+=2
print(liste[len(liste)-1])