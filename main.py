import random

fileHeroes = "heroes.txt"
fileVillains = "villains.txt"
fileWeapons = "weapons.txt"

def load_data(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = file.readlines()
    return random.choice(data).strip()

def calculate_attack(weapon):
    return 10 + random.randint(0, len(weapon))

hero = load_data(fileHeroes)
villain = load_data(fileVillains)

hero_weapon = load_data(fileWeapons)
villain_weapon = load_data(fileWeapons)

while villain_weapon == hero_weapon:
    villain_weapon = load_data(fileWeapons)

hero_health = 100
villain_health = 100

print(f"{hero} has {hero_weapon} ({hero_health} HP)")
print(f"{villain} has {villain_weapon} ({villain_health} HP)")

while hero_health > 0 and villain_health > 0:
    hero_attack = calculate_attack(hero_weapon)
    villain_health = villain_health - hero_attack
    if villain_health < 0:
        villain_health = 0
    print(f"{hero} hits with {hero_weapon} for {hero_attack}. {villain} HP: {villain_health}")

    if villain_health > 0:
        villain_attack = calculate_attack(villain_weapon)
        hero_health = hero_health - villain_attack
        if hero_health < 0:
            hero_health = 0
        print(f"{villain} hits with {villain_weapon} for {villain_attack}. {hero} HP: {hero_health}")

if hero_health > 0: 
    print(f"{hero} saves the day!")
else:
    print("The Dark Side wins!")