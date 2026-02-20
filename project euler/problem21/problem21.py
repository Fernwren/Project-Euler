def find_div(number):
    sum=0
    for divisor in range(1,number):
        if number%divisor==0:
            sum+=divisor
            
    return sum

sum=0

for subject in range(1,10000):
    
    pair=find_div(subject)

    if pair<10000 and subject==find_div(pair):
        if pair==subject:
            pass
        else:
            sum+=subject

print(sum)
