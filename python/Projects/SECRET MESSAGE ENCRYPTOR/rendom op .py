import random
import time

class Character:
    def __init__(self, name, hp, max_hp, energy, attack_power):
        self.name = name
        self.hp = hp
        self.max_hp = max_hp
        self.energy = energy
        self.attack_power = attack_power

    def is_alive(self):
        return self.hp > 0

def print_status(player, enemy):
    print("\n" + "="*40)
    print(f"🔥 {player.name} | HP: {player.hp}/{player.max_hp} | Energy: {player.energy}")
    print(f"👹 {enemy.name} | HP: {enemy.hp}/{enemy.max_hp}")
    print("="*40)

def anime_battle():
    print("🌟 WELCOME TO ANIME BATTLE ARENA! 🌟")
    hero_name = input("Apne Anime Hero ka naam likhein (e.g., Goku, Naruto, Levi, gojo, saska): ")
    if not hero_name.strip():
        hero_name = "Shadow Hero"

    player = Character(hero_name, 120, 120, 50, 18)
    
    enemies = [
        Character("Rogue Ninja", 80, 80, 30, 12),
        Character("Demon General", 110, 110, 40, 16),
        Character("Dark Lord Overlord", 150, 150, 60, 22),
        Character("obito ", 190, 190, 60, 24),
    ]

    for stage, enemy in enumerate(enemies, 1):
        print(f"\n⚔️ STAGE {stage}: {enemy.name} saamne aa gaya hai! ⚔️")
        time.sleep(1)

        while player.is_alive() and enemy.is_alive():
            print_status(player, enemy)
            print("\nApna Move Chunein:")
            print("1. Basic Katana Strike (Free | Damage: ~18)")
            print("2. Ultimate Anime Blast (Cost: 20 Energy | Damage: ~38)")
            print("3. Charge Chakra/Energy (+25 Energy)")
            print("4. Senzu Bean / Healing Potion (+35 HP | Cost: 15 Energy)")

            choice = input("Enter move number (1-4): ")
            print("-" * 30)

            # Player Turn
            if choice == "1":
                dmg = random.randint(player.attack_power - 4, player.attack_power + 5)
                enemy.hp = max(0, enemy.hp - dmg)
                print(f"⚡ {player.name} ne tez katana attack kiya! {enemy.name} ko {dmg} damage hua!")
            
            elif choice == "2":
                if player.energy >= 20:
                    player.energy -= 20
                    dmg = random.randint(32, 45)
                    enemy.hp = max(0, enemy.hp - dmg)
                    print(f"💥 KAMEHAMEHA / RASENGAN!! {player.name} ne Ultimate Attack kiya! {dmg} MASSIVE DAMAGE!")
                else:
                    print("❌ Energy kam hai! Aapne turn miss kar diya!")

            elif choice == "3":
                player.energy = min(100, player.energy + 25)
                print(f"✨ {player.name} ne apni energy charge ki! (+25 Energy)")

            elif choice == "4":
                if player.energy >= 15:
                    player.energy -= 15
                    heal = 35
                    player.hp = min(player.max_hp, player.hp + heal)
                    print(f"💚 {player.name} ne healing potion piya! HP +{heal} badh gayi!")
                else:
                    print("❌ Heal karne ke liye enough energy nahi hai!")
            else:
                print("⚠️ Galat button dabaya! Turn waste ho gaya.")

            time.sleep(1)

            # Check if enemy is defeated
            if not enemy.is_alive():
                print(f"\n🎉 SHANDAAR! Aapne {enemy.name} ko hara diya!")
                player.hp = min(player.max_hp, player.hp + 30)
                player.energy = min(100, player.energy + 20)
                print("🎁 Victory Bonus: +30 HP aur +20 Energy mili!")
                time.sleep(1.5)
                break

            # Enemy Turn
            enemy_move =   random.choice(["attack", "attack", "special"])
            if enemy_move == "attack":
                edmg = random.randint(enemy.attack_power - 3, enemy.attack_power + 4)
                player.hp = max(0, player.hp - edmg)
                print(f"🩸 {enemy.name} ne hamla kiya! Aapko {edmg} damage hua.")
            else:
                edmg = random.randint(enemy.attack_power + 5, enemy.attack_power + 10)
                player.hp = max(0, player.hp - edmg)
                print(f"🔥 {enemy.name} ne DARK CURSE ATTACK kiya! Aapko {edmg} heavy damage hua!")

            time.sleep(1)

        if not player.is_alive():
            print(f"\n💀 GAME OVER! {enemy.name} ne {player.name} ko hara diya...")
            return

    print(f"\n🏆 CONGRATULATIONS {player.name.upper()}! Aapne saare villains ko hara kar Anime World bacha liya! 🏆")

if __name__ == "__main__":
    anime_battle()
