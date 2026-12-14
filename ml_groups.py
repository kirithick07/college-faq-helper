hours=[1,2,2,3,9,10,11,12]
centers=[hours[0],hours[1]]
for round_number in range(1,5): 
    groups=[[],[]]
    for value in hours:
        first=abs(value-centers[0])
        second=abs(value-centers[1])
        groups[0 if first<=second else 1].append(value)
    centers=[round(sum(group)/len(group),1) for group in groups]
    print("Round",round_number,groups,"centers",centers)
       
    