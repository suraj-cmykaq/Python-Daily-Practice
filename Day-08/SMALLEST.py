arr = [45, 12, 89, 7]

if len(arr) == 0:
    print("List is empty")

else:
    smallest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num

    print("Smallest:", smallest)