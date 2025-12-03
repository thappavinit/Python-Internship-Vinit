import random

adjectives = ["Global", "Certified", "Senior", "Dynamic", "Creative", "Master"]
roles = ["Meme", "Unicorn", "Vibes", "Innovation", "Dream", "Chaos"]
suffixes = ["Engineer", "Strategist", "Architect", "Director", "Specialist"]

while True:
    title = f"{random.choice(adjectives)} {random.choice(roles)} {random.choice(suffixes)}"
    print("Your Fake Job Title:", title)

    again = input("Generate another? (yes/no): ").lower()
    if again != "yes":
        break
