# ============================================
#   HOGWARTS HOUSE SORTER
#   Conditionals Demonstration
# ============================================

print("=" * 50)
print("        THE HOGWARTS SORTING HAT")
print("=" * 50)
print()
print("  Answer the questions honestly.")
print("  The Sorting Hat will decide your fate.")
print()

# --- STRING inputs ---
name       = input("Enter your full name       : ")

# --- INTEGER inputs ---
bravery    = int(input("Rate your bravery (1-10)   : "))
loyalty    = int(input("Rate your loyalty (1-10)   : "))
wisdom     = int(input("Rate your wisdom  (1-10)   : "))
ambition   = int(input("Rate your ambition (1-10)  : "))

# --- Calculations ---
total = bravery + loyalty + wisdom + ambition

# --- Determine the dominant trait ---
house = ""
traits = ""
animal = ""
colors = ""

if bravery >= loyalty and bravery >= wisdom and bravery >= ambition:
    house  = "GRYFFINDOR"
    traits = "Brave, Daring, Nerve, and Chivalry"
    animal = "Lion"
    colors = "Scarlet and Gold"

elif ambition >= loyalty and ambition >= wisdom and ambition >= bravery:
    house  = "SLYTHERIN"
    traits = "Ambitious, Cunning, Resourceful, and Shrewd"
    animal = "Serpent"
    colors = "Green and Silver"

elif wisdom >= loyalty and wisdom >= bravery and wisdom >= ambition:
    house  = "RAVENCLAW"
    traits = "Wise, Witty, Creative, and Sharp-minded"
    animal = "Eagle"
    colors = "Blue and Bronze"

elif loyalty >= bravery and loyalty >= wisdom and loyalty >= ambition:
    house  = "HUFFLEPUFF"
    traits = "Loyal, Patient, Fair, and Hard-working"
    animal = "Badger"
    colors = "Yellow and Black"

else:
    house  = "UNDECIDED"
    traits = "Truly one of a kind"
    animal = "Unknown"
    colors = "Unknown"

# --- Display Results ---
print()
print("=" * 50)
print("         SORTING HAT RESULTS")
print("=" * 50)
print(f"  Name          : {name}")
print("-" * 50)
print(f"  Bravery       : {bravery} / 10")
print(f"  Loyalty       : {loyalty} / 10")
print(f"  Wisdom        : {wisdom} / 10")
print(f"  Ambition      : {ambition} / 10")
print(f"  Total Score   : {total} / 40")
print("-" * 50)
print(f"  House         : {house}")
print(f"  Traits        : {traits}")
print(f"  Animal        : {animal}")
print(f"  Colors        : {colors}")
print("=" * 50)
print()

# --- Summary sentence ---
print("THE SORTING HAT SPEAKS:")
print(f"  {name}, after careful consideration,")
print(f"  the Sorting Hat places you in {house}!")
print(f"  Your house traits are: {traits}.")
print(f"  Your house animal is the {animal},")
print(f"  and your colors are {colors}.")
print()
print("=" * 50)
