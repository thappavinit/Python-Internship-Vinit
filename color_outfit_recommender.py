mood_to_color = {
    "happy": "Yellow",
    "sad": "Blue",
    "angry": "Red",
    "relaxed": "Green",
    "energetic": "Orange",
    "stressed": "Light Blue"
}

color_to_outfit = {
    "Yellow": "a bright yellow t-shirt",
    "Blue": "a calming blue hoodie",
    "Red": "a bold red jacket",
    "Green": "a soothing green shirt",
    "Orange": "an energetic orange jersey",
    "Light Blue": "a peaceful sky-blue kurta"
}

mood = input("Enter your mood: ").lower()

if mood in mood_to_color:
    color = mood_to_color[mood]
    outfit = color_to_outfit[color]
    print(f"\nRecommended Color: {color}")
    print(f"Suggested Outfit: Wear {outfit} today!")
else:
    print("Mood not recognized, try 'happy', 'sad', 'relaxed', etc.")
