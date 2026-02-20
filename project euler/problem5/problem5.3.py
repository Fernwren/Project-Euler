def ebob(num1,num2):
    while num2!=0:
        num1,num2=num2,num1%num2
    return num1


answer=1
for multiplier in range(2,21):
    answer=answer*(multiplier/ebob(multiplier,answer))

print(answer)