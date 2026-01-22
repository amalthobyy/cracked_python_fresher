pantry = {
    "chicken": 500,
    "lemon": 2,
    "cumin": 24,
    "paprika": 18,
    "chilli powder": 7,
    "yogurt": 300,
    "oil": 450,
    "onion": 5,
    "garlic": 9,
    "ginger": 2,
    "tomato puree": 125,
    "almonds": 75,
    "rice": 500,
    "coriander": 20,
    "lime": 3,
    "pepper": 8,
    "egg": 6,
    "pizza": 2,
    "spam": 1,
}


recipes = {
    "Butter chicken": [
        "chicken",
        "lemon",
        "cumin",
        "paprika",
        "chilli powder",
        "yogurt",
        "oil",
        "onion",
        "garlic",
        "ginger",
        "tomato puree",
        "almonds",
        "rice",
        "coriander",
        "lime",
    ],
    "Chicken and chips": [
        "chicken",
        "potatoes",
        "salt",
        "malt vinegar",
    ],
    "Pizza": [
        "pizza",
    ],
    "Egg sandwich": [
        "egg",
        "bread",
        "butter",
    ],
    "Beans on toast": [
        "beans",
        "bread",
    ],
    "Spam a la tin": [
        "spam",
        "tin opener",
        "spoon",
    ],
}




def cook_recipe(recipe_name):
    global pantry
    recipe = recipes.get(recipe_name)
    if recipe:
        for ingredient in recipe:
            if ingredient in pantry:
                pantry[ingredient] -= 1
            else:
                print(f"Ingredient '{ingredient}' not found in pantry.can't make {recipe_name}")
                return
        print(f"Successfully cooked {recipe_name}!")
    else:
        print(f"Error: Recipe '{recipe_name}' not found.")


def pantry_items():
    print("\nRemaining pantry items:")
    for key, value in pantry.items():
        print(f"{key}:{value}")


def menu():
    recipe_names = list(recipes.keys())
    print("Menu")
    for index, item in enumerate(recipe_names, start=1):
        print(f"{index}.{item}")        


def main():
    menu()
    recipe_names = list(recipes.keys())
    choice = int(input("Enter the number of your order:"))
    if 1 <= choice <=len(recipe_names):  
        recipe_name = recipe_names[choice-1]
        cook_recipe(recipe_name)
        pantry_items()
    else:
        print("Invalid Menu munber")    






if __name__=="__main__":
    main()