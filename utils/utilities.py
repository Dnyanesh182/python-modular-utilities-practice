import random

def generate_random_number(start, end):
    return random.randint(start, end)

def random_choice(items):
    return random.choice(items)

def roll_dice():
    return random.randint(1, 6)