import time
gold = 0
hero = 1

def battle(hp):
    global gold
    print(f"\n--- Ninja {hero} ---")
    while hp > 0:
        print(f"Slicing... HP: {hp}")
        hp -= 100
        time.sleep(0.1)
    gold += 500
    print(f"Win! Gold: {gold}")

while hero <= 20:
    battle(100)
    price = hero * 1000
    if gold >= price:
        gold -= price
        hero += 1
        print("UPGRADED!")
    else:
        print("FIGHTING...")

print("\n--- FINAL LEVEL REACHED ---")
