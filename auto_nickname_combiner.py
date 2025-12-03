import random

first = input("Enter your first name: ")
last = input("Enter your last name: ")

nick1 = first[:3] + last[-3:]
nick2 = last[:3] + first[-3:]
nick3 = first[:2] + last[:2] + "X"
nick4 = random.choice([nick1, nick2, nick3])

print("\nGenerated Nicknames:")
print(nick1)
print(nick2)
print(nick3)
print("Random Pick:", nick4)
