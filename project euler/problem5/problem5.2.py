loop_check=True
a=1
while loop_check:
    for divider in range(1,21):
        if a%divider!=0:
            break
    else:
        loop_check=False
    a+=1

print(a-1)
