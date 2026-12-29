import random
import time

def legend_cricket_game():
    print("=========================================")
    print("    🏏  WELCOME TO: LEGEND CRICKET  🏏   ")
    print("=========================================")
    player_name = input("Apne Legend batsman ka naam likhein: ")
    
    score = 0
    bowlers_defeated = 0
    
    bowlers = [
        {"name": "Rookie Spinner", "target": 12},
        {"name": "Fast Pacer", "target": 15},
        {"name": "Swing Master", "target": 18},
        {"name": "Yorker King", "target": 20},
        {"name": "Legend Mystery Bowler", "target": 25}
    ]

    print(f"\nSwagat hai {player_name}! Agar aapka aur bowler ka number same aaya to aap OUT ho jayenge!\n")
    time.sleep(1)

    for stage, bowler in enumerate(bowlers, 1):
        b_name = bowler["name"]
        target = bowler["target"]
        current_runs = 0
        
        print(f"--- ROUND {stage}: Bowler '{b_name}' (Target: {target} Runs) ---")

        while current_runs < target:
            try:
                bat = int(input("Apna shot chunein (1 se 6 ke beech number likhein): "))
                if bat < 1 or bat > 6:
                    print("⚠️ Kripya sirf 1 se 6 ke beech number dalein!")
                    continue
            except ValueError:
                print("⚠️ Kripya sirf number likhein!")
                continue

            bowl = random.randint(1, 6)
            print(f"⚾ Bowler ne {bowl} dala | 🏏 Aapne {bat} mara!")

            if bat == bowl:
                print(f"\n 👆CLEAN BOWLED! Aap {b_name} ki ball par OUT ho gaye... Game Over!")
                if bowlers_defeated > 3:
                    print(f"🎊 CONGRATULATIONS {player_name.upper()}! Out hone se pehle aapne {bowlers_defeated} bowlers ko haraya!")
                print(f"Player: {player_name} | Total Points: {score}")
                return
            else:
                current_runs += bat
                score += bat * 10  # Har run ke 10 points
                print(f"Runs: {current_runs}/{target} | Total Points: {score}")

        bowlers_defeated += 1
        print(f"\n🎉 Shandaar! Aapne {b_name} ka target pura kar liya!")
        
        # 3 se zyada bowlers (competitors) harane par Congratulations
        if bowlers_defeated > 3:
            print(f"🌟 CONGRATULATIONS {player_name.upper()}! Aapne 3 se zyada ({bowlers_defeated}) bowlers ko hara diya hai! 🌟")
        
        print()
        time.sleep(1)

    print("=========================================")
    print(f"🏆 CONGRATULATIONS {player_name.upper()}! AAP CRICKET KE ASLI LEGEND BAN GAYE! 🏆")
    print(f"Player: {player_name} | Total Points: {score}")
    print("=========================================")

if __name__ == "__main__":
    legend_cricket_game()
