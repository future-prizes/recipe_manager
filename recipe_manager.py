from recipe import Recipe
import json
import os

os.makedirs("recipes", exist_ok=True)

# show a single recipe #
def show_recipe(recipe):
    if os.path.exists(f"recipes\\{recipe}.txt"):
        with open(f"recipes\\{recipe}.txt", encoding="UTF-8") as string:
            fetched = json.loads(string.read())
            shown_recipe = Recipe(**fetched)
            print(f"""
Name: {shown_recipe.name}
""")
            print(
f"""Type: {shown_recipe.type}
""")
            print(
f"""Style: {shown_recipe.style}""")
            print("""
Ingredients:""")
            for i in shown_recipe.ingredients:
                print(f"""
{i["item"]}: {i["quantity"]}{i["unit"]}""")
            print("\n")
            step = 0
            for m in shown_recipe.method:
                step +=1
                print(f"{step}. {m}")
            print("\n")
            if shown_recipe.rating:
                print(f"Rating: {shown_recipe.rating}", "\n")
            else:
                print("No rating yet")
    else:
        print("Recipe does not exist!", "\n")

def get_all_recipes():
    files = os.listdir("recipes\\")
    recipe_list = []
    for f in files:
        recipe = f.replace(".txt", "")
        recipe = recipe.replace("_", " ")
        recipe_list.append(recipe)
    return recipe_list

def add_ingredients(ingredients_list):
    ingredient = input("Enter an ingredient: ")
    quantity = input("Enter the amount: ")
    unit = input("Enter the unit (g, ml, etc): ")
    ingredient_template = {
        "item":ingredient, 
        "quantity":quantity, 
        "unit": unit}
    ingredients_list.append(ingredient_template)
    another = input("Add another ingredient? y/n ")
    if another =="y":
        return add_ingredients(ingredients_list)
    else:
        return ingredients_list

def add_method(method):
    print("Next, enter the method of the recipe", "\n")
    step = input("Enter the next step: ")
    method.append(step)
    another = input("Add another step? y/n ")
    if another =="y":
        return add_method(method)
    else:
        return method

# create recipe, uses functions above # 

def create_recipe():
    ingredients_list = []
    method = []
    
    new_recipe = input("New recipe's name: ").strip().lower().replace(" ", "_")
    new_recipe_type = input("Type of the recipe: ")
    new_recipe_style = input("Style of the recipe: ")

    finished_i = add_ingredients(ingredients_list)
    finished_m = add_method(method)

    while True:
        rating = input("Choose a rating out of 5 ")
        if rating in ("1","2","3","4","5"):
            break
    
    recipe = {
        "name":new_recipe, 
        "type":new_recipe_type,
        "style":new_recipe_style,
        "ingredients":finished_i,
        "method":finished_m,
        "rating": rating if rating else None
        }
    
    
    recipe_dump = json.dumps(recipe, indent=4)

    if os.path.exists(f"recipes\\{new_recipe}.txt"):
        print("Recipe already exists!")
        main_menu()
    else:
        print(f"New recipe: {new_recipe} created!")
        with open(f"recipes\\{new_recipe}.txt", "x") as recipe:
            recipe.write(recipe_dump)

# delete a recipe

def delete_recipe(recipe):
    if os.path.exists(f"recipes\\{recipe}.txt"):
        os.remove(f"recipes\\{recipe}.txt")
        print("Recipe", recipe, "deleted!")
        main_menu()
    else: 
        print("Recipe does not exist")
        main_menu()

# edit a recipe #

def edit_recipe(recipe):
    if os.path.exists(f"recipes\\{recipe}.txt"):
        with open(f"recipes\\{recipe}.txt", encoding="UTF-8") as string:
            fetched = json.loads(string.read())
    else:
        print("recipe not found")
        main_menu()
        return 

    part = input(
    """Enter what part of the recipe to edit:
    Name
    Type
    Style
    Ingredients
    Method
    Rating

    """).strip().lower()

    if part == "type":
        new_type = input("Enter the new type ")
        fetched["type"] = new_type
        edit_uploader(fetched, recipe)
    elif part == "name":
        new_name = input("Enter the new name ")
        new_filename = new_name.strip().lower().replace(" ", "_")
        fetched["name"] = new_name
        edit_uploader(fetched, recipe, new_filename)
    elif part =="style":
        new_style = input("Enter the new style ")
        fetched["style"] = new_style
        edit_uploader(fetched, recipe)
    elif part == "ingredients":
        ingredients = []
        new_ingredients = add_ingredients(ingredients)
        fetched["ingredients"] = new_ingredients
        edit_uploader(fetched, recipe)
    elif part =="method":
        method = []
        new_method = add_method(method)
        fetched["method"] = new_method
        edit_uploader(fetched, recipe)
    elif part =="rating":  
        while True:
            new_rating = input("Choose a rating out of 5 ")
            if new_rating in ("1","2","3","4","5"):
                break
        fetched["rating"] = new_rating
        edit_uploader(fetched, recipe)
    else:
        print("part not in recipe ")

    print(fetched["name"], "edited & saved")

def edit_uploader(fetched, recipe, filename=None):
    dumped = json.dumps(fetched, indent=4)
    if filename:
        try:
            os.rename(f"recipes\\{recipe}.txt", f"recipes\\{filename}.txt") 
        except FileExistsError:
            print("A recipe with that name already exists")
            main_menu()
    
    with open(f"recipes\\{filename if filename else recipe}.txt", "w") as edit_recipe:
        edit_recipe.write(dumped)

def exit():
    menu = input("Go back to main menu? Type exit to quit ").strip().lower()
    if menu == "exit":
        print("Goodbye!")
        os._exit(1)
    else:
        main_menu()
    

# main menu function, contains root functions. Other functions
# loop back on to at as a fallback

def main_menu():
    print(
    """
    *****************************
    * Welcome to Recipe Manager *
    *****************************
    """)
    try:
        choice = int(input(
    """What would you like to do? 

    1. Pick a recipe by name    
    2. Search for a recipe
    3. Edit a recipe
    4. See all recipes
    5. Create a recipe
    6. Delete a recipe
    7. Exit

    """))

        if choice == 1:
            all_recipes = get_all_recipes()
            print("\n\n".join(all_recipes))
            print("\n")
            chosen_recipe = input("Enter the recipe name: ").strip().lower()
            input_string = chosen_recipe.replace(" ", "_")
            show_recipe(input_string)
            exit()

        elif choice ==2:
            all_recipes= get_all_recipes()
            search_string = input("Enter a term to search for: ").strip().lower()
            while len(search_string) <3:
                print("Enter at least 3 characters: ")
                search_string = input("Enter a term to search for: ").strip().lower()

            matches = list(filter(lambda e: search_string in e, all_recipes))
        
            if len(matches) ==0:
                print("No matches found", "\n")
                exit()
            else:
                print("Found matching recipes:", "\n")
            for m in matches:
                print(m)
                exit()

        elif choice ==3:
            all_recipes = get_all_recipes()
            print("\n\n".join(all_recipes))
            recipe = input("Choose a recipe to edit: ") 
            input_string = recipe.replace(" ", "_")       
            show_recipe(input_string)

            edit_recipe(input_string)
            exit()

        elif choice ==4:
            print(
    """
    All recipes 
    """)
            all_recipes = get_all_recipes()
            print("\n\n".join(all_recipes),"\n")
            exit()

        elif choice ==5:
            create_recipe()
            main_menu()

        elif choice ==6:
            to_delete = input("Enter a recipe to delete: ").strip().lower()
            to_delete = to_delete.replace(" ", "_")
            confirm = input("Are you sure? y/n ").strip().lower()
            if confirm == "y":
                delete_recipe(to_delete)
                exit()
            else:
                main_menu()

        elif choice ==7:
            print("Goodbye!")
            os._exit(1)
    except ValueError:
        print("Please enter a number between 1 and 7")
        main_menu() 

# ensures main menu function loads on process start

if __name__== "__main__":
    main_menu()