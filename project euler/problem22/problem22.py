def arrange(liste):
    counter=len(liste[0])
    newlist=[]
    component=""
    for index in range(counter):
        if liste[0][index]=="," or index==counter-1:
            newlist.append(component)
            component=""
        elif liste[0][index]=='"':
            continue
        else:
            component=component+liste[0][index]
    return newlist
def alp_value(liste):
    total=0
    for i in range(len(liste)):
        sum=0
        for t in liste[i]:
            sum+=(ord(t.lower())-96)
        sum=sum*(i+1)
        total+=sum
    return total


names=open(r"C:\Users\geçici\Desktop\project euler\problem22\0022_names.txt","r")
names=arrange(names.readlines())
names.sort()

print(alp_value(names))

