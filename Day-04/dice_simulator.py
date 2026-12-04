import random

n = int(input("How many times do you want to roll the dice? "))

if n < 1:
    print("Please enter a positive number.")

else:
    numbers = []

    # Generate dice rolls
    for i in range(n):
        num = random.randint(1, 6)
        numbers.append(num)

    print("\nDice results:", numbers)

    # Count frequency of each dice value
    frequency = {}

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    print("\nFrequency of each dice value:")

    for value in range(1, 7):
        print(value, "appeared", frequency.get(value, 0), "times")

    # Find the most frequent value
    max_frequency = max(frequency.values())

    most_frequent = []

    for value, count in frequency.items():
        if count == max_frequency:
            most_frequent.append(value)

    print("\nMost frequent dice value(s):", most_frequent)
    print("Maximum frequency:", max_frequency)