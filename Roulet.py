from cs50 import get_string,get_int
import random
people= get_int("Enter the number of people: ")
a =[]
for i in range(people):
    b=get_string(f"Enter the name for the {i+1} participate: ")
    a.append(b)

print(f"The winner is: {random.choice(a)}")