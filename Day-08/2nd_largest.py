arr=[99,99,89,45,67,87,54,78,98]

largest=float('-inf')
second_largest=float('-inf')

for num in arr:
    if num>largest:
        second_largest=largest
        largest=num
    elif num<largest and num>second_largest:
        second_largest=num
        
if second_largest == float('-inf'):
    print("Second largest distinct element does not exist")
        
print("second_largest",second_largest)
