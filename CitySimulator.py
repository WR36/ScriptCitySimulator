import random
import os

# === Main city parameters ===
city = {
    "population": 1000,   # Number of citizens
    "food": 500,          # Food supplies
    "money": 1000,        # Amount of money
    "mood": 70,           # Citizens' mood (0–100)
    "year": 1             # Current year
}

# Log file name
LOG_FILE = "city_log.txt"


# === Initialization: create file at first launch ===
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", encoding="utf-8") as log:
        log.write(
            f"Year {city['year']} | "
            f"Population: {city['population']} | "
            f"Food: {city['food']} | "
            f"Money: {city['money']} | "
            f"Mood: {city['mood']}\n"
        )


# === Action and event functions ===

def random_event(c: dict):
    """Random event affecting the resources."""
    c["food"] += random.randint(-30, 30)
    c["money"] += random.randint(-50, 50)
    c["mood"] += random.randint(-5, 5)
    c["population"] += random.randint(20, 100)


def ferma(c: dict):
    """Build a farm — increases food but costs money."""
    c["food"] += 150
    c["money"] -= 200
    c["year"] += 1


def zavod(c: dict):
    """Build a factory — increases profit but decreases mood and consumes food."""
    c["money"] += 300
    c["food"] -= 50
    c["mood"] -= 10
    c["year"] += 1


def park(c: dict):
    """Build a park — improves mood but costs money."""
    c["mood"] += 15
    c["money"] -= 150
    c["year"] += 1


# === Main game loop ===
try:
    while True:
        # --- Load the last state from file ---
        with open(LOG_FILE, "r", encoding="utf-8") as log:
            lines = log.readlines()

            if lines:
                last_line = lines[-1].strip()
                try:
                    parts = last_line.split(" | ")
                    city["year"] = int(parts[0].split()[1])
                    city["population"] = int(parts[1].split(":")[1])
                    city["food"] = int(parts[2].split(":")[1])
                    city["money"] = int(parts[3].split(":")[1])
                    city["mood"] = int(parts[4].split(":")[1])
                except Exception:
                    print("⚠️ Log reading error. File is corrupted — creating new log.")
                    with open(LOG_FILE, "w", encoding="utf-8") as new_log:
                        new_log.write(
                            "Year 1 | Population: 1000 | Food: 500 | Money: 1000 | Mood: 70\n"
                        )
                    continue

        # --- Display current city state ---
        print("\n=====================")
        print(f"📅 Year: {city['year']}")
        print(f"👥 Population: {city['population']}")
        print(f"🍞 Food: {city['food']}")
        print(f"💰 Money: {city['money']}")
        print(f"😊 Mood: {city['mood']}")
        print("=====================")

        # --- Win/Loss conditions ---
        if city["food"] <= 0:
            print("❌ You lost — food supplies have run out.")
            break
        if city["mood"] <= 0:
            print("❌ You lost — people rebelled.")
            break
        if city["money"] <= 0:
            print("The city is bankrupt 💀 Citizens abandoned it, treasury is empty...")
            break
        if city["money"] >= 10000:
            print("🏆 Victory! Your city prospers and swims in gold!")
            break
        if city["population"] >= 5000:
            print("🏙️ Victory! Your city turned into a metropolis!")
            break

        # --- Player actions ---
        print("\nChoose an action:")
        print("1. 🧑‍🌾 Build a farm (+food, -money)")
        print("2. 🏭 Build a factory (+money, -food, -mood)")
        print("3. 🌳 Build a park (+mood, -money)")
        print("4. ⏭ Skip a year")
        choice = input("Your choice: ")

        # --- Choice handling ---
        if choice == "1":
            ferma(city)
        elif choice == "2":
            zavod(city)
        elif choice == "3":
            park(city)
        elif choice == "4":
            city["year"] += 1
        else:
            print("⚠️ Invalid input. Try again.")
            continue

        # --- Random event ---
        random_event(city)

        # --- Save updated state to log ---
        with open(LOG_FILE, "a", encoding="utf-8") as log:
            log.write(
                f"Year {city['year']} | "
                f"Population: {city['population']} | "
                f"Food: {city['food']} | "
                f"Money: {city['money']} | "
                f"Mood: {city['mood']}\n"
            )

        # --- Display updated state ---
        print("\n📘 Updated city state:")
        print(f"Year {city['year']} | Population: {city['population']} | "
              f"Food: {city['food']} | Money: {city['money']} | Mood: {city['mood']}")

# === Handle Ctrl+C (KeyboardInterrupt) ===
except KeyboardInterrupt:
    print("\n\n🛑 Game interrupted by user (Ctrl+C).")
    print("💾 Last state saved in city_log.txt.")
