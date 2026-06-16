ingredients = ["water","milk", "black tea"]
ingredients.append("sugar")
print(f"Ingredients: {ingredients}")

strong_brew = ["black tea", "water"] * 3

print(f"Strong brew: {strong_brew}")
# converting string into array so we can perform all array operations
raw_spice_data = bytearray(b"CINNAMON")

raw_spice_data = raw_spice_data.replace(b"CINNA", b"GINGER")

print(f"Raw spice data: {raw_spice_data}")

