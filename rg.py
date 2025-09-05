import random

recipe_data = {
    "South Indian": [
        ("Hyderabadi Dum Biryani 🍗🍚", "lunch", [("Basmati rice", "75g"), ("Chicken", "100g"), ("Onion", "0.5"), ("Yogurt", "2 tbsp"), ("Spices", "to taste")],
         "Aromatic biryani cooked on dum with layers of rice and marinated chicken.",
         ["Soak rice for 30 minutes.", "Marinate chicken with yogurt and spices for 1 hour.", "Fry onions till golden.",
          "Parboil rice with whole spices.", "Layer chicken, rice, and fried onions.", "Seal pot and cook on dum.", "Serve with raita."]),
        ("Masala Dosa with Sambar & Chutney 🥞", "breakfast", [("Dosa batter", "60g"), ("Potato", "1 small"), ("Onion", "0.25"), ("Tamarind", "1 tsp"), ("Coconut", "20g")],
         "Crispy dosa with spiced potato filling, served with chutney and sambar.",
         ["Prepare dosa batter by soaking, grinding, fermenting overnight.", "Cook potatoes with spices for masala.",
          "Make sambar with tamarind, dal, and veggies.", "Grind coconut chutney.", "Spread dosa, add potato filling, fold and serve."]),
        ("Chettinad Chicken Curry 🍛", "dinner", [("Chicken", "100g"), ("Onion", "0.5"), ("Tomato", "0.5"), ("Chettinad masala", "1 tbsp")],
         "Fiery chicken curry with freshly ground Chettinad spices.",
         ["Roast and grind spices into masala paste.", "Sauté onion, tomato, and masala.", "Add chicken and cook until tender.", "Simmer until curry thickens.", "Serve with parotta or rice."]),
        ("Aappam with Stew 🥥", "dinner", [("Aappam batter", "60g"), ("Coconut milk", "50ml"), ("Vegetables", "50g"), ("Spices", "to taste")],
         "Soft appam with vegetable coconut milk stew.",
         ["Prepare appam batter by fermenting rice and coconut mix overnight.", "Cook appams on curved pan till edges are lacy.", "Make stew with vegetables and coconut milk.", "Serve hot together."]),
        ("Mysore Pak 🍬", "dessert", [("Gram flour", "20g"), ("Sugar", "40g"), ("Ghee", "30g")],
         "Rich sweet made with ghee, gram flour, and sugar.",
         ["Roast gram flour lightly.", "Boil sugar into one-string syrup.", "Slowly add roasted flour while stirring.", "Pour in hot ghee continuously.", "Set mixture in tray and cut pieces."])
    ],
    "North Indian": [
        ("Dal Makhani 🫘", "dinner", [("Black dal", "60g"), ("Butter", "1 tbsp"), ("Tomato", "1"), ("Cream", "1 tbsp")],
         "Slow-cooked black dal with butter and cream.",
         ["Soak dal overnight.", "Cook till soft with spices.", "Add tomato paste, butter, and simmer.", "Finish with cream.", "Serve with naan or rice."]),
        ("Shahi Paneer 🧀", "lunch", [("Paneer", "50g"), ("Cashew", "5"), ("Tomato", "1"), ("Cream", "1 tbsp")],
         "Royal paneer curry in creamy cashew-tomato gravy.",
         ["Soak cashews and grind into paste.", "Cook tomatoes with spices.", "Add cashew paste, cream, and paneer cubes.", "Simmer until thick.", "Serve with naan."]),
        ("Rogan Josh 🍖", "dinner", [("Mutton", "120g"), ("Onion", "0.5"), ("Yogurt", "2 tbsp"), ("Spices", "to taste")],
         "Kashmiri mutton curry rich with spices and yogurt.",
         ["Marinate mutton with yogurt and spices.", "Cook onions and add mutton.", "Simmer until meat is soft.", "Serve hot with rice."]),
        ("Chole Bhature 🍲", "breakfast", [("Chickpeas", "60g"), ("Flour", "60g"), ("Onion", "0.5"), ("Spices", "to taste")],
         "Fluffy fried bread served with spicy chickpeas.",
         ["Soak chickpeas overnight and cook with spices.", "Knead dough for bhature.", "Roll into circles and deep fry.", "Serve with chole."]),
        ("Jalebi 🍯", "dessert", [("Flour", "30g"), ("Sugar", "40g"), ("Ghee", "20g")],
         "Crispy fried spirals soaked in sugar syrup.",
         ["Make batter and ferment for a few hours.", "Pipe batter in hot ghee into spirals.", "Fry till crisp.", "Dip in sugar syrup and serve."])
    ],
    "Continental": [
        ("Pancakes 🥞", "breakfast", [("Flour", "60g"), ("Egg", "1"), ("Milk", "50ml"), ("Sugar", "1 tbsp")],
         "Fluffy pancakes with syrup.",
         ["Mix flour, egg, milk, and sugar.", "Pour batter on hot pan.", "Cook both sides till golden.", "Serve with syrup."]),
        ("Caesar Salad 🥗", "lunch", [("Lettuce", "50g"), ("Croutons", "20g"), ("Cheese", "20g"), ("Dressing", "2 tbsp")],
         "Classic salad with lettuce, croutons, cheese, and dressing.",
         ["Chop lettuce.", "Add croutons and cheese.", "Drizzle with dressing.", "Toss and serve."]),
        ("Grilled Chicken 🍗", "dinner", [("Chicken breast", "120g"), ("Olive oil", "1 tbsp"), ("Herbs", "to taste")],
         "Juicy grilled chicken with herbs.",
         ["Marinate chicken with oil and herbs.", "Grill till cooked through.", "Serve hot with veggies."]),
        ("Pasta Alfredo 🍝", "dinner", [("Pasta", "60g"), ("Cream", "30ml"), ("Cheese", "20g"), ("Garlic", "1 clove")],
         "Creamy pasta with Alfredo sauce.",
         ["Cook pasta till al dente.", "Prepare sauce with cream, cheese, garlic.", "Mix pasta with sauce.", "Serve hot."]),
        ("Brownie 🍫", "dessert", [("Flour", "30g"), ("Cocoa powder", "20g"), ("Sugar", "40g"), ("Butter", "20g")],
         "Chocolatey baked brownie squares.",
         ["Mix flour, cocoa, sugar, butter.", "Bake until set.", "Cut into squares.", "Serve warm."])
    ]
}

def adjust_quantity(qty, people):
    try:
        if any(c.isdigit() for c in qty):
            num = "".join([ch for ch in qty if ch.isdigit() or ch == "."])
            unit = qty.replace(num, "").strip()
            return str(round(float(num)*people, 2)) + " " + unit
        else:
            return qty
    except:
        return qty

def find_recipes(cuisine_choice, meal_choice, ingredients_list):
    results = []
    for recipe in recipe_data[cuisine_choice]:
        name, category, ingredients, desc, steps = recipe
        if category == meal_choice:
            matched = sum(1 for ing, _ in ingredients if ing.lower() in ingredients_list)
            if matched > 0:
                results.append(recipe + (matched,))
    return results

print("🍽️ Welcome to the Original Recipe Suggestor 🍽️\n")

print("1 - South Indian")
print("2 - North Indian")
print("3 - Continental")
cuisine_map = {1: "South Indian", 2: "North Indian", 3: "Continental"}
cuisine_choice = int(input("Choose cuisine (1-3): ").strip())
cuisine = cuisine_map.get(cuisine_choice)
if not cuisine:
    print("Sorry, we don't have that cuisine.")
    exit()

print("1 - Breakfast")
print("2 - Lunch")
print("3 - Dinner")
print("4 - Dessert")
meal_map = {"1": "breakfast", "2": "lunch", "3": "dinner", "4": "dessert"}
meal_choice = input("Which meal (1-4)? ").strip()
meal = meal_map.get(meal_choice)
if not meal:
    print("Sorry, we don't have that meal.")
    exit()

people = int(input("Number of people: "))
user_ingredients = [x.strip().lower() for x in input("Enter available ingredients (comma separated): ").split(",")]

options = find_recipes(cuisine, meal, user_ingredients)

if not options:
    print(f"No exact matches found. Here are some {meal} dishes in {cuisine}:")
    for r in recipe_data[cuisine]:
        if r[1] == meal:
            print(f"- {r[0]} : {r[3]}")
else:
    print(f"\nRecommended {meal} dishes in {cuisine}:")
    for r in options:
        print(f"- {r[0]} ({r[-1]} ingredients matched)")
    choice = input("\nEnter the dish you want to cook: ").strip()
    selected = None
    for r in recipe_data[cuisine]:
        if r[0].lower() == choice.lower():
            selected = r
            break
    if selected:
        print(f"\nIngredients for {people} people:")
        for ing, qty in selected[2]:
            print(f"- {ing}: {adjust_quantity(qty, people)}")
        print("\nSteps:")
        for i, s in enumerate(selected[4], 1):
            print(f"{i}. {s}")
    else:
        print("Recipe not found.")
