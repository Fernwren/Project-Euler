def division(divident,dividor,result=""):
    passant=0
    while divident!=0:
        if dividor>divident:
            divident*=10
            if passant==0:
                result+="."
                passant+=1
        else:
            repeat=0
            while divident>=dividor:
                divident-=dividor
                repeat+=1
            result+=str(repeat)

    return float(result)

print(division(1,7))

