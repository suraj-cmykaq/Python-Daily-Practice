n = int(input("Enter a number: "))

if n < 0:
    print("Enter a positive number")
elif n == 0:
    print("No terms to display")
elif n == 1:
    print(0)
else:
    prev = 0
    current = 1

    print(prev, current, end=" ")

    for i in range(n - 2):
        next_num = prev + current
        print(next_num, end=" ")

        prev = current
        current = next_num