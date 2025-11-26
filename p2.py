
#---------------
#---THIS CODE GENRETET BY AI
#---------------------


# -------- GLOBAL CATEGORY TABLE --------
global_categories = {
    "apple": "fruit",
    "banana": "fruit",
    "mango": "fruit",
    "orange": "fruit",

    "potato": "vegetable",
    "tomato": "vegetable",
    "onion": "vegetable",
    "carrot": "vegetable",

    "milk": "dairy",
    "curd": "dairy",
    "paneer": "dairy",
    "cheese": "dairy",
    "butter": "dairy",
    "oil": "cooking"
}

# -------- SHOP TYPES --------
shop_items = {
    "dairy": ["milk", "curd", "paneer", "cheese", "butter"],
    "fruit": ["apple", "banana", "mango", "orange"],
    "vegetable": ["potato", "tomato", "onion", "carrot"],
    "grocery": ["oil"]
}

# ---------- STEP 1 : SHOP TYPE ----------
shop_type = input("Enter your shop type (dairy / fruit / vegetable / grocery): ").lower()

if shop_type not in shop_items:
    print("Unknown shop type!")
    exit()

print("\nThis shop sells:")
for i in shop_items[shop_type]:
    print(" -", i)

# ---------- STORAGE ----------
items_total = {}
category_total = {}
overall_total = 0

# ---------- STEP 2 : MAIN LOOP ----------
while True:
    item = input("\nEnter item name: ").lower()

    # --- GLOBAL CATEGORY DETECT ---
    if item in global_categories:
        category = global_categories[item]
    else:
        print(f"⚠ '{item}' item is not in the system.")
        print("Available categories:", ["fruit", "vegetable", "dairy", "cooking"])
        category = input(f"Choose category for '{item}': ").lower()
        if category not in ["fruit", "vegetable", "dairy", "cooking"]:
            print("❌ Invalid category! Entry skipped.")
            continue
        global_categories[item] = category

    qty = int(input("Enter quantity: "))

    # --- CONFIRM ENTRY ---
    print(f"\nYou entered: Item: {item}, Quantity: {qty}, Category: {category}")
    confirm = input("Is this correct? (yes/no): ").lower()

    if confirm == "yes":
        items_total[item] = items_total.get(item, 0) + qty
        category_total[category] = category_total.get(category, 0) + qty
        overall_total += qty
        print(f"✔ '{item}' added successfully!")
    else:
        print(f"❌ Entry for '{item}' discarded.")

    cont = input("Add more items? (yes/no): ").lower()
    if cont == "no":
        break

# ---------- SORT BY QUANTITY ----------
sorted_items = sorted(items_total.items(), key=lambda x: x[1], reverse=True)

# ---------- PRINT BOX MODEL ----------
print("\n" + "="*50)
print("ITEMS SUMMARY (Sorted by Quantity)")
print("="*50)
print(f"+{'Item':<15}+{'Quantity':<10}+{'Category':<15}+")
print(f"+{'-'*15}+{'-'*10}+{'-'*15}+")

for item, qty in sorted_items:
    cat = global_categories[item]
    print(f"|{item:<15}|{qty:<10}|{cat:<15}|")

print(f"+{'-'*15}+{'-'*10}+{'-'*15}+")
print(f"Total Quantity: {overall_total}")
print("="*50)
