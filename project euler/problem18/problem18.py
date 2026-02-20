def new_list(liste):
    i=0
    while i<len(liste)-1:
        liste[i]=(liste[i])[slice(0,len(liste[i])-1)]
        i+=1
    return liste
def arrange_list(liste2):
    permanent=[]
    for i in range(0,len(liste2)):
        lenght=0
        temp=[]
        a=""
        while lenght<len(liste2[i]):
            a+=(liste2[i])[lenght]
            if lenght==len(liste2[i])-1:
                temp.append(int(a))
                a=""
                break        
            if (liste2[i])[lenght+1]==" ":
                temp.append(int(a))
                a=""
                lenght+=1
            lenght+=1 
        permanent.append(temp)
    return permanent
def add_pair(dictionary, key, value):
    if key in dictionary:
        dictionary[key].append(value)
    else:
        dictionary[key] = [value]
def first(dictionary):
    for i in dictionary:
        return i
def last(dictionary):
    for i in dictionary:
        pass
    return i

f=open(r"C:\Users\geçici\Desktop\project euler\problem18\triangle.txt","r")
triangle=arrange_list(new_list(f.readlines()))


perm={75:[0]}
temp={}

for row in range(1,len(triangle)):

    for col in range(row+1):
        
        if col==0:
            add_pair(temp,triangle[row][col]+first(perm),col)
        elif col==row:
            add_pair(temp,triangle[row][col]+last(perm),col)  
        else:   
            
            for eachkey in perm:
                
                for values in perm.get(eachkey):
                    if col== values or (col-1)==values:
                        add_pair(temp,triangle[row][col]+eachkey,col)

    perm=temp.copy()
    temp={}            


print(max(perm.keys()))

