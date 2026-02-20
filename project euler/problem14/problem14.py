number=2
chain=1
chain_list=[]

import math

while number < 1000000:

    chain=1
    replica_number=number

    while math.log2(replica_number) != int(math.log2(replica_number)):
        
        if replica_number % 2 == 0:
            replica_number = replica_number / 2
            chain +=1

        elif replica_number % 2 == 1:
            replica_number = 3 * replica_number + 1
            chain += 1

    chain =  chain + (int(math.log2(replica_number)))
        
    chain_list.append(float(str(chain)+"."+str(number)))
    
    number += 1

print(max(chain_list))


