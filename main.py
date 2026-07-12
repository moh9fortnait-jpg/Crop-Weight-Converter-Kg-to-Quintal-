# Crop Weight Converter
# A practical tool to convert harvest weights from Kilograms to Quintals.

print("--- Harvest Weight Converter ---")

# Getting crop details from the user
crop_name = input("Enter the name of the harvested crop (e.g., Wheat, Potatoes): ").strip().capitalize()
weight_kg = float(input(f"Enter the total weight of {crop_name} in Kilograms (kg): "))

# 1 Quintal = 100 Kilograms
# Dividing by 100 to get the weight in quintals
weight_quintal = weight_kg / 100

print("\n--- Market Weight Report ---")
print(f"Crop Type: {crop_name}")
print(f"Weight in Kilograms: {weight_kg:.2f} kg")
print("-----------------------------------")
print(f"📊 Total Weight in Quintals: {weight_quintal:.2f} Qintar (قنطار)")

# Giving a small evaluation based on the size of the harvest
if weight_quintal >= 50:
    print("\n🌟 Wow! That is a massive harvest. Great year for the farm!")
elif 10 <= weight_quintal < 50:
    print("\n👍 Good job! This is a solid, healthy yield for the market.")
else:
    print("\n🌱 Small harvest, but every single yield counts for the season.")

print("\nKeep tracking your farm's productivity!")