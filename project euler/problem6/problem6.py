def karelerin_toplami(a,b,w=0):
    for x in range(a,b+1):
        w=x*x+w
    return w

def toplamlarin_kareleri(p,r,s=0):
    for x in range(p,r+1):
        s=s+x
    s=s*s
    return s

print (toplamlarin_kareleri(1,100)-karelerin_toplami(1,100))       