"""
Day 1 Project: Band Name Generator
A fun program that generates creative band names based on user input.
"""

# Welcome message
print("Welcome to the Band Name Generator! 🎸")
print("-" * 50)

# Get user input
city_name = input("What's the name of the city you grew up in?\n> ")
pet_name = input("What's your pet's name?\n> ")

# Generate band name
band_name = f"{city_name} {pet_name}"

# Display result
print("\n" + "=" * 50)
print(f"Your band name is: {band_name} 🎵")
print("=" * 50)
