import random
def dice_roll(sides):
    """Simulates rolling a dice with given number of sides."""
    result = random.randint(1, sides)

print("Rolling a 6-sided die:", dice_roll(6))
print("Rolling a 20-sided die:", dice_roll(20))