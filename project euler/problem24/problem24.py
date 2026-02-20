nums=[]
for i in range(10):
    nums.append(i)

def factorial(num):
    factorial=1
    for t in range(num,0,-1):
        factorial=factorial*t
    return factorial
def arrange(liste):
    a=""
    for i in range(len(liste)):
        a=a+str(liste[i])
    return int(a)

outcome=[]

for i in range(len(nums)-1):
    nums[i],nums[i+1]=nums[i+1],nums[i]
    outcome.append(arrange(nums))

print(outcome)
    





