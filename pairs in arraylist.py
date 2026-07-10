arr =[1,4,45,6,10,-8]
k=16
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==k:
            print((arr[i],arr[j]))
