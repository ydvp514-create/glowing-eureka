# --- Shop  Category  ---
shop_categories = {
    "dairy": {
        "milk": "dairy",
        "curd": "dairy",
        "paneer": "dairy",
        "cheese": "dairy",
        "butter": "dairy"
    },
    "fruit": {
        "apple": "fruit",
        "banana": "fruit",
        "mango": "fruit",
        "orange": "fruit"
    },
    "vegetable": {
        "potato": "vegetable",
        "tomato": "vegetable",
        "onion": "vegetable",
        "carrot": "vegetable"
    }
}

# -----------
# STEP 1: Ask shop type
#            ----------------
shop_type = input("Enter your shop type (dairy/fruit/vegetable): ").lower()

if shop_type not in shop_categories:
    print("Unknown shop type!")
    exit()

print(f"\nAvailable items for {shop_type} shop:")
for item in shop_categories[shop_type].keys():
    print(" -", item)


#       ------------------
# Storage
# ---------
items_total = {}
category_total = {}
overall_total = 0

# ----             ---------
# STEP 2: Main Input Loop
#     ---------------
while True:
    item = input("\nEnter item name: ").lower()

    # --------------- Auto detect ---------------
    if item in shop_categories[shop_type]:
        category = shop_categories[shop_type][item]
        print(f"Category detected: {category}")

    else:
        # -------- UNKNOWN ITEM CASE --------
        print("* This item is not listed in your shop.")
        print("Available categories:", list(shop_categories.keys()))
        
        # Ask user to choose category
        category = input(f"Enter category for '{item}': ").lower()

        # If wrong category chosen
        if category not in shop_categories:
            print("Invalid category! Setting category = 'unknown'")
            category = "unknown"
        else:
            # Save this new item permanently inside the shop type
            shop_categories[shop_type][item] = category
            print(f"✔ '{item}' added to category '{category}' successfully!")

    qty = int(input("Enter quantity: "))

    # Add totals
    items_total[item] = items_total.get(item, 0) + qty
    category_total[category] = category_total.get(category, 0) + qty
    overall_total += qty

    # Ask continue
    choice = input("Add more items? (yes/no): ").lower()
    if choice == "no":
        break



# PRINT REPORT

print("\n*** ITEM TOTALS ***")
for i, q in items_total.items():
    print(f"{i} : {q}")

print("\n*** CATEGORY TOTALS ***")
for c, q in category_total.items():
    print(f"{c} : {q}")

print("\n*** OVERALL TOTAL ***")
print(overall_total)

print("\n ~ System Updated Item List:", shop_categories[shop_type])
