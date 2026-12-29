import sys
import time

# ANSI Escape Sequences for styling text
BOLD_WHITE = "\033[1;37m"
BOLD_RED = "\033[1;31m"
RESET = "\033[0m"

# Song lyrics structured with custom timing configurations
lyrics = [
    ("Zamane ki tarah hum bhi tode hain gaye...", 3),
    ("Aise tanha toh na the, tanha chhode hain gaye.", 4.0),
    ("Humne wahin lagaya dil...", 2.5),
    ("Jahan dil lagana mana tha!", 3),
    ("Aakhir wahin kiye sajde...", 2.5),
    ("Jahan sar jhukana mana tha.", 3),
    ("Yoon zindagi bita di jahan pe...", 3.0),
    ("Ek pal bhi bitana mana tha.", 4.0),
]

def play_lyrics():
    print("\n--- Playing: Humne Wahin Lagaya Dil ---\n")

    for index, (line, pause_time) in enumerate(lyrics):
        # Alternate colors: Even indices get White, Odd indices get Red
        current_color = BOLD_WHITE if index % 2 == 0 else BOLD_RED

        # Apply the color first, then flush it so it doesn't add hidden spaces
        sys.stdout.write(current_color)
        sys.stdout.flush()

        # Print character by character smoothly
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)  # Character typing speed

        # Reset formatting and move to the next line
        sys.stdout.write(RESET + "\n")
        sys.stdout.flush()

        # Pause before the next line starts
        time.sleep(pause_time)

if __name__ == "__main__":
    play_lyrics()
