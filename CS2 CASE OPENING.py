import random

# -----------------------------
# Define Items and Probabilities
# -----------------------------
cases = {
    "Fracture Case": {
        "items": {
            "Mil-Spec": ["P250 | Cassette", "Negev | Ultralight", "SG 553 | Ol' Rusty", "P90 | Freight", "P2000 | Gnarled", "PP-Bizon | Runic", "SSG 08 | Mainframe 001"],
            "Restricted": ["MP5-SD | Kitbash", "Galil AR | Connexion", "MAC-10 | Allure", "Tec-9 | Brother", "MAG-7 | Monster Call"],
            "Classified": ["XM1014 | Entombed", "Glock-18 | Vogue", "M4A4 | Tooth Fairy"],
            "Covert": ["AK-47 | Legion of Anubis", "ADesert Eagle | Printstream"],
            "Legendary": ["Nomad Knife | Fade", "Nomad Knife | Crimson Web", "Nomad Knife | Slaughter", "Nomad Knife | Case Hardened", "Nomad Knife | Stained", "Nomad Knife | Blue Steel", "Paracord Knife | Crimson Web", "Paracord Knife | Fade", "Paracord Knife | Case Hardened"]
        },
        "probabilities": {
            "Mil-Spec": 0.79,
            "Restricted": 0.15,
            "Classified": 0.03,
            "Covert": 0.0064,
            "Legendary": 0.0026
        }
    },
    "Operation Danktide Case": {
        "items": {
            "Mil-Spec": ["Dual Berettas | Tread", "AUG | Plague", "PP-Bizon | Lumen", "G3SG1 | Keeping Tabs", "MP7 | Guerrilla", "XM1014 | Watchdog", "USP-S | Black Lotus"],
            "Restricted": ["M4A4 | Spider Lily", "MP9 | Mount Fuji", "FAMAS | ZX Spectron", "Five-SeveN | Boost Protocol", "MAG-7 | BI83 Spectrum"],
            "Classified": ["Glock-18 | Snack Attack", "SSG 08 | Turbo Peek", "MAC-10 | Toybox"],
            "Covert": ["Desert Eagle | Ocean Drive", "AK-47 | Leet Museo"],
            "Legendary": ["Bowie Knife | Gamma Doppler", "Bowie Knife | Lore", "Bowie Knife | Autotronic", "Bowie Knife | Freehand", "Bowie Knife | Black Laminate", "Butterfly Knife | Lore", "Butterfly Knife | Gamma Doppler", "Butterfly Knife | Freehand", "Butterfly Knife | Bright Water"]
        },
        "probabilities": {
            "Mil-Spec": 0.79,
            "Restricted": 0.15,
            "Classified": 0.03,
            "Covert": 0.0064,
            "Legendary": 0.0026
        }
    }
}

# -----------------------------
# Player Inventory
# -----------------------------
inventory = []


# -----------------------------
# Functions
# -----------------------------
def choose_rarity(case_name):
    case = cases[case_name]
    return random.choices(
        population=list(case["probabilities"].keys()),
        weights=list(case["probabilities"].values()),
        k=1
    )[0]


def open_case(case_name):
    rarity = choose_rarity(case_name)
    item = random.choice(cases[case_name]["items"][rarity])
    inventory.append(item)
    return f"You got a {rarity} item: {item}!"


def show_inventory():
    print("\n--- Your Inventory ---")
    if not inventory:
        print("Empty")
    else:
        for idx, item in enumerate(inventory, start=1):
            print(f"{idx}. {item}")
    print("---------------------\n")


# -----------------------------
# Main Game Loop
# -----------------------------
def main():
    print("Welcome to Python CS:GO Case Simulator!\n")

    while True:
        print("Available cases:")
        for case_name in cases:
            print(f"- {case_name}")

        choice = input("\nEnter case name to open (or 'exit' to quit, 'inventory' to see items): ").strip()

        if choice.lower() == "exit":
            print("Thanks for playing!")
            break
        elif choice.lower() == "inventory":
            show_inventory()
            continue
        elif choice not in cases:
            print("Invalid case name! Try again.\n")
            continue

        print(open_case(choice))
        print()


if __name__ == "__main__":
    main()