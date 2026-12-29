import random
import time

def legend_game():
    print("=========================================")
    print("      ⚔️  WELCOME TO: LEGEND  ⚔️      ")
    print("=========================================")
    player_name = input("Apne Legend yodha ka naam likhein: ")
    
    player_hp = 120
    potions = 4
    score = 0
    defeated_count = 0  # Kitne dushman haraye uska count
    
    monsters = [
        {"name": "Shadow Goblin", "hp": 40, "max_atk": 12, "bonus": 100},
        {"name": "Stone Golem", "hp": 55, "max_atk": 16, "bonus": 150},
        {"name": "Fire Drake", "hp": 70, "max_atk": 20, "bonus": 200},
        {"name": "Ice Titan", "hp": 85, "max_atk": 24, "bonus": 300},
        {"name": "Dark Lord Malakor", "hp": 100, "max_atk": 28, "bonus": 500}
    ]

    print(f"\nSwagat hai, Legend {player_name}! Aapke samne {len(monsters)} competitors hain.\n")
    time.sleep(1)

    for stage, monster in enumerate(monsters, 1):
        m_name = monster["name"]
        m_hp = monster["hp"]
        print(f"--- STAGE {stage}: {m_name} samne aa gaya hai! (HP: {m_hp}) ---")

        while m_hp > 0 and player_hp > 0:
            print(f"\n[{player_name} HP: {player_hp} | Potions: {potions} | Points: {score}]  VS  [{m_name} HP: {m_hp}]")
            print("1. Sword Attack (Normal)")
            print("2. Power Strike (High Damage, par miss ho sakta hai)")
            print("3. Heal Potion (+35 HP)")
            
            choice = input("Apna move chunein (1/2/3): ")

            if choice == "1":
                dmg = random.randint(18, 28)
                m_hp -= dmg
                score += dmg * 2
                print(f"⚔️ Aapne {m_name} par vaar kiya aur {dmg} damage diya!")
            
            elif choice == "2":
                if random.random() > 0.30:
                    dmg = random.randint(35, 50)
                    m_hp -= dmg
                    score += dmg * 3
                    print(f"🔥 Zabardast Power Strike! {m_name} ko {dmg} ka bhari damage hua!")
                else:
                    print("💨 Oh no! Aapka Power Strike miss ho gaya!")
            
            elif choice == "3":
                if potions > 0:
                    heal = 35
                    player_hp = min(120, player_hp + heal)
                    potions -= 1
                    print(f"🧪 Aapne potion piya! Ab aapki HP {player_hp} hai.")
                else:
                    print("❌ Aapke paas koi potion nahi bacha hai!")
                    continue
            else:
                print("⚠️ Galat option! Kripya 1, 2, ya 3 dabayein.")
                continue

            # Check if monster is defeated
            if m_hp <= 0:
                defeated_count += 1
                score += monster["bonus"]
                print(f"\n🎉 Shandaar! Aapne {m_name} ko hara diya! (+{monster['bonus']} Bonus Points)")
                
                # 3 se zyada competitor harane par Congratulations wish
                if defeated_count > 3:
                    print(f"🌟 CONGRATULATIONS {player_name.upper()}! Aapne 3 se zyada ({defeated_count}) competitors ko hara diya hai! 🌟")
                
                print()
                time.sleep(1)
                break

            # Monster's turn
            m_dmg = random.randint(5, monster["max_atk"])
            player_hp -= m_dmg
            print(f"💥 {m_name} ne palatwar kiya aur aapko {m_dmg} damage diya!")

        if player_hp <= 0:
            print("\n💀 Aap haar gaye... Game Over!")
            if defeated_count > 3:
                print(f"🎊 CONGRATULATIONS {player_name.upper()}! Haarne ke bawajood aapne {defeated_count} competitors ko haraya!")
            print(f"Player: {player_name} | Competitors Defeated: {defeated_count} | Total Points: {score}")
            return

    print("=========================================")
    print(f"🏆 CONGRATULATIONS {player_name.upper()}! AAPNE SABHI {defeated_count} COMPETITORS KO HARA DIYA! 🏆")
    print(f"Player: {player_name} | Total Points: {score}")
    print("=========================================")

if __name__ == "__main__":
    legend_game()