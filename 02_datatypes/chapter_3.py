# Integers
black_tea_grams = 14
print(type(black_tea_grams))
print(f"ID of black_tea_grams {black_tea_grams} is {id(black_tea_grams)}")
black_tea_grams = "14"
print(type(black_tea_grams))
print(f"ID of black_tea_grams {black_tea_grams} is {id(black_tea_grams)}")

milk_liters = 7
servings   = 4
milk_per_seving = milk_liters / servings
print(f"Milk per serving: {milk_per_seving} liters")
print(type(milk_per_seving))

totals_tea_bags = 7
pots = 4
#The // operator means integer (floor) division — it divides and drops any decimal part.
#Because 7 ÷ 4 = 1.75 → only the integer part (1) is kept.
bags_per_pot = totals_tea_bags // pots
print(f"Bags per pot: {bags_per_pot}")

totals_candamom_pod = 10
pos_per_cup = 3
leftover_pods = totals_candamom_pod % pos_per_cup
print(f"leftover_pods: {leftover_pods}")