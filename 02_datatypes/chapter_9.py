##SETS


essentials_spices = {'salt', 'pepper', 'cumin', 'turmeric','cardamon', 'ginger', 'cinnamon'}

optional_spices = {'saffron', 'nutmeg', 'cloves', 'mace', 'star anise','ginger'}

#// Union 
all_spices =  essentials_spices | optional_spices

print(f"ALL spices: {all_spices}")
# // Intersection
common_spices = essentials_spices & optional_spices
print(f"Common spices: {common_spices}")
# // Difference
only_in_essential = essentials_spices - optional_spices
print(f"Only in essential spices: {only_in_essential}")


print(f"Is 'cloves' in essentials spices?: {'cloves' in optional_spices}" )