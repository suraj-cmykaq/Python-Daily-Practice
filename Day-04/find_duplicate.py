arr=[2,3,4,5,2]

duplicate=False

for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]==arr[j]:
            duplicate=True
            break
    if duplicate:
        break
    
print("duplicate_found",duplicate)