from datetime import datetime

festivals = {
    "Diwali": "2025-10-20",
    "Holi": "2025-03-14",
    "Eid": "2025-04-10",
    "Christmas": "2025-12-25"
}

today = datetime.now().date()

print("Checking festival reminders...\n")

for fest, date_str in festivals.items():
    fest_date = datetime.strptime(date_str, "%Y-%m-%d").date()

    if fest_date == today:
        print(f"🎉 Today is {fest}! Enjoy the celebration!")
    elif (fest_date - today).days <= 7 and fest_date > today:
        print(f"⏳ {fest} is coming in {(fest_date - today).days} days!")
    else:
        pass
