import random

def get_random_number():
    """Returns a random number between 1 and 100"""
    return random.randint(1, 100)

def get_random_greeting():
    """Returns a random greeting"""
    greetings = ["Hello!", "Hi there!", "Hey!", "Greetings!", "Howdy!"]
    return random.choice(greetings)

# This runs if you test the file directly
if __name__ == "__main__":
    print(f"Test - Random number: {get_random_number()}")
    print(f"Test - Random greeting: {get_random_greeting()}")