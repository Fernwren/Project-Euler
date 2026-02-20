a=2**1000

summary=0
for index in range(0,len(str(a))):
    summary=summary+int((str(a))[index])

print(summary)