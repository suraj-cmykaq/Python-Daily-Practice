arr=[8,4,56,78,98]
target=56
found=False

for i in range(len(arr)):
    if arr[i]==target:
        print("target found at index,",i)
        found=True
        break
    
    if found==False:
        print("target not found")