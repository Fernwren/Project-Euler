numbers= input("?")
list_1=[]

def calculator(index):
    digit50=''
    for a in range (index,index+50):
        digit50 =digit50 + numbers[a] 
    digit50=int(digit50)
    return digit50

for x in range(0,4951,50):
    list_1.append(calculator(x))

numbers=str(sum(list_1))
first_ten=""

for x in range (0,10):
    first_ten=first_ten+numbers[x]

print(first_ten)





