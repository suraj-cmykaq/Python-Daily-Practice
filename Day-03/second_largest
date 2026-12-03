
arr = [5, 8, 77, 98, 980, 65]

largest = float('-inf')
second_largest = float('-inf')

for num in arr:

    if num > largest:
        second_largest = largest
        largest = num

    elif num < largest and num > second_largest:
        second_largest = num

if second_largest == float('-inf'):
    print("No second largest element")
else:
    print("Second largest:", second_largest)
