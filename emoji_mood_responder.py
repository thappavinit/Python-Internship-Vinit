# Emoji Mood Responder

moods = {
    "happy": ("😊", "Great! Keep smiling!"),
    "sad": ("😢", "It's okay, better days are coming."),
    "angry": ("😡", "Take a deep breath… it will pass."),
    "excited": ("🤩", "Awesome! Enjoy the moment!"),
    "bored": ("😐", "Maybe try something fun or creative!"),
    "tired": ("🥱", "Get some rest, you deserve it!")
}

mood = input("How are you feeling today? ").lower()

if mood in moods:
    emoji, message = moods[mood]
    print(f"{emoji}  {message}")
else:
    print("🙂 I may not know that mood, but I hope you have a good day!")
