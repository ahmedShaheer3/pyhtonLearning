# Strings
chai_type = "Ginger chai"
customer_name = "Priya"

print(f"Order for {customer_name}: {chai_type}")
chai_description = "Aromatic and Bold"
#→ start index (inclusive)

#8 → stop index (exclusive)

#2 → step (take every 2nd character)
print(f"Description: {chai_description[0:8:2]}") 
#The [::-1] means reverse the string.

#Start to end, step = -1 → go backward.

#So "Aromatic and Bold" becomes "dloB dna citamorA"
print(f"Description: {chai_description[::-1]}")

