def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# Yahan apna year badal kar check karein
year = 2026 

if is_leap(year):
    print(f"Haan! {year} ek Leap Year hai.")
else:
    print(f"Nahi, {year} ek Leap Year nahi hai.")

next_year = year + 1
while not is_leap(next_year):
    next_year += 1

prev_year = year - 1
while not is_leap(prev_year):
    prev_year -= 1

print(f"Isse pehle wala leap year {prev_year} mein tha.")
print(f"Iske baad agla leap year {next_year} mein hoga.")
