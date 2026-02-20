def factorial(num):
    result=1
    for i in range(2,num+1):
        result*=i
    return result


def sum_of_number(num):   
    sum=0
    for i in str(num):
        sum+=int(i)
    return sum

print(sum_of_number(factorial(100)))