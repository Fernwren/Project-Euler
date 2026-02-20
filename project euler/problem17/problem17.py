one_to_twenty=["","one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","thirteen","fourteen","fifteen","sixteen","seventeen","eighteen","nineteen"]
twenty_tohundred=["","","twenty","thirty","forty","fifty","sixty","seventy","eighty","ninety"]

def convert_and_sum(i):
    char=0
    while i>0:

        if i<20:
            char+=len(one_to_twenty[i])
            i=i-i
        
        elif i<100:
            char+=len(twenty_tohundred[int(str(i)[0])])
            i=i-int(str(i)[0])*10

        elif i<1000:
            char+=len(one_to_twenty[int(str(i)[0])])+len("hundred")
            i=i-int(str(i)[0])*100
            if i>0:
                char+=len("and")

        else:
            char+=len("onethousand")
            i=i-i

    return char    





total_char=0
for i in range(1,1001):
    total_char+=convert_and_sum(i)
print(total_char)
    