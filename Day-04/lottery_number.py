
import random

n = int(input("How many lottery numbers do you want? "))

if n < 1 or n > 100:
    print("Please select a number between 1 and 100")

else:
    numbers = random.sample(range(1, 101), n)
    numbers.sort()
    print("Lottery numbers:", numbers)
