nums=[0,1,0,3,12]
result=[]
zero_count=0
for n in nums:
    if n!=0:
        result.append(n)
    else:
        zero_count+=1
result=result+[0]*zero_count
print(result)
        


