import random
import time

def legend_treasure_game():
    print("=========================================")
    print("   🗝️  WELCOME TO: LEGEND TREASURE  🗝️   ")
    print("=========================================")
    player_name = input("Apne Legend khiladi ka naam likhein: ")
    
    score = 0
    stages_cleared = 0
    total_stages = 5

    print(f"\nSwagat hai {player_name}! Aapko {total_stages} band darwazo (doors) ke secret code todne hain.\n")
    time.sleep(1)

    for stage in range(1, total_stages + 1):
        max_num = stage * 5  # Har stage par mushkil badhegi (5, 10, 15, 20, 25)
        secret_code = random.randint(1, max_num)
        attempts = 3

        print(f"--- STAGE {stage}: Darwaze ka code 1 se {max_num} ke beech hai ---")

        while attempts > 0:
            try:
                guess = int(input(f"Code guess karein (Bache hue mauke: {attempts}): "))
            except ValueError:
                print("⚠️ Kripya sirf number likhein!")
                continue

            if guess == secret_code:
                stages_cleared += 1
                earned_points = attempts * 100
                score += earned_points
                print(f"🔓 Sahi jawab! Darwaza khul gaya! (+{earned_points} Points)")

                # 3 se zyada stage/competitor par karne par Congratulations
                if stages_cleared > 3:
                    print(f"🌟 CONGRATULATIONS {player_name.upper()}! Aapne 3 se zyada ({stages_cleared}) stages jeet liye hain! 🌟")
                
                print()
                time.sleep(1)
                break
            elif guess < secret_code:
                print("⬆️ Code isse BADA (High) hai!")
            else:
                print("⬇️ Code isse CHHOTA (Low) hai!")

            attempts -= 1

        # Agar 3 mauko me nahi khula to Game Over
        if attempts == 0:
            print(f"\n💥 Galat code! Darwaza lock ho gaya (Sahi code {secret_code} tha)... Game Over!")
            if stages_cleared > 3:
                print(f"🎊 CONGRATULATIONS {player_name.upper()}! Haarne se pehle aapne {stages_cleared} stages par kiye!")
            print(f"Player: {player_name} | Total Points: {score}")
            return

    print("=========================================")
    print(f"🏆 CONGRATULATIONS {player_name.upper()}! AAPNE LEGEND TREASURE JEET LIYA! 🏆")
    print(f"Player: {player_name} | Total Points: {score}")
    print("=========================================")

if __name__ == "__main__":
    legend_treasure_game()
