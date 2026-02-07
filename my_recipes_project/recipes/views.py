from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')

def recipes_list(request):
    recipes_data = [
        {"name": "Spaghetti Carbonara", "description": "A classic Italian pasta dish.", "id": 1},
        {"name": "Chicken Tikka Masala", "description": "A popular Indian curry dish.", "id": 2},
        {"name": "Beef Stroganoff", "description": "A Russian dish with sautéed beef in a creamy sauce.", "id": 3},
    ]
    return render(request, 'recipes_list.html', {'recipes': recipes_data})

def recipe_detail(request, recipe_id):
    recipe_details = {
        1: {
            "name": "Spaghetti Carbonara",
            "description": "A classic Italian pasta dish.",
            "recipe": """Ingredients:
            - 200g spaghetti
            - 100g pancetta
            - 2 large eggs
            - 50g Pecorino cheese
            - 50g Parmesan cheese
            - Freshly ground black pepper
            - Salt
            Instructions:
            1. Cook the spaghetti in a large pot of boiling salted water until al dente.
            2. In a separate pan, fry the pancetta until crispy.
            3. Beat the eggs in a bowl, then mix in the grated Pecorino and Parmesan cheeses.
            4. Drain the spaghetti and return it to the pot. Quickly mix in the pancetta and egg mixture.
            5. Season with freshly ground black pepper and serve immediately."""
        },
        2: {
            "name": "Chicken Tikka Masala",
            "description": "A popular Indian curry dish.",
            "recipe": """Ingredients:
            - 500g chicken breast, cut into cubes
            - 200g yogurt
            - 2 tbsp tikka masala spice mix
            - 1 onion, finely chopped
            - 2 garlic cloves, minced
            - 1 tbsp ginger, grated
            - 400g canned tomatoes
            - 200ml cream
            Instructions:
            1. Marinate the chicken in yogurt and tikka masala spice mix for at least 1 hour.
            2. In a large pan, sauté the onion, garlic, and ginger until soft.
            3. Add the marinated chicken and cook until browned.
            4. Stir in the canned tomatoes and simmer for 20 minutes.
            5. Add the cream and cook for another 5 minutes. Serve with rice or naan bread."""
        },
        3: {
            "name": "Beef Stroganoff",
            "description": "A Russian dish with sautéed beef in a creamy sauce.",
            "recipe": """Ingredients:
            - 500g beef sirloin, thinly sliced
            - 1 onion, finely chopped
            - 200g mushrooms, sliced
            - 2 tbsp flour
            - 200ml beef broth
            - 150ml sour cream
            - 1 tbsp Dijon mustard
            Instructions:
            1. In a large pan, sauté the onion and mushrooms until soft.
            2. Add the beef and cook until browned.
            3. Sprinkle the flour over the beef and stir to coat.
            4. Gradually add the beef broth, stirring constantly, and bring to a simmer.
            5. Stir in the sour cream and Dijon mustard, and cook for another 5 minutes. Serve with rice or noodles."""
        }
    }
    recipe = recipe_details.get(recipe_id)
    return render(request, 'recipe_detail.html', {'recipe': recipe})