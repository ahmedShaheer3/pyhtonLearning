# Tuples

masala_spices = ("cardamom", "cloves","cinnamom")

(spice1, spice2, spice3) = masala_spices

print(f"Main masala spices: {spice1}, {spice2}, {spice3}") 

ginger_ratio, cardamom_ratio = 2, 1
print(f"Ginger to cardamom ratio: {ginger_ratio}:{cardamom_ratio}")
ginger_ratio, cardamom_ratio = cardamom_ratio, ginger_ratio
print(f"Ginger to cardamom ratio: {ginger_ratio}:{cardamom_ratio}")

print(f"Is ginger in masala spices? {'ginger' in masala_spices}")