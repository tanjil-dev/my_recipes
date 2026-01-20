[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/TACIe8OL)
# SDEV 2401 - Assignment 1 Templates, Urls, and Views

This assignment is designed to help you understand the fundamentals of Django's templating system, URL routing, and views. You will learn how to create templates, set up URL patterns, and write views to handle requests and render responses.

## Intructions

### Part 1: Creating the project and app.

1. Create a virtual environment and install required packages from the `requirements.txt` file.

2. Create a new project called `my_recipes_project` and run the commands needed to setup the database

3. Create an App called `recipes` in your project and ensure that your settings file is updated to include this app.

### Part 2: Create the templates, urls and views for the home page.

1. Add the file `base_template.html` to the `templates` directory of your project. Make the required changes to the file as indicated by the comments in the file.

2. Create a new template called `home.html` in the recipes app templates directory as discussed in the lecture, and extend the base template file created in the previous step.

- Add the following to the "content" block:
```html
<div class="max-w-2xl mx-auto">
    <h1 class="text-2xl font-bold mb-4">Welcome to My Recipes</h1>
    <p class="mb-4">Discover and share your favorite recipes!</p>
</div>
```
3. Create a view in the `views.py` that will render the `home.html` template when the user visits the home page.

4. Set up the URL routing so that when a user visits the root URL (`/`), they are directed to the home page view you created in the previous step, also ensure that the apps urls are routed in the main project urls file.

5. Once the link is working and you can see the home page update the "base_template.html" file to include the correct link to the home page using the jinja url template tag.

### Part 3: Creating the urls and views for the recipes list page.

1. Create a new template called `recipes_list.html` in the recipes app templates directory as discussed in the lecture, and extend the base template file created in the previous step.
- Update the "title" block to be "Recipes List"
- Update content block to include the following:
```html
<div class="max-w-2xl mx-auto">
    <h1 class="text-2xl font-bold mb-4">Recipes List</h1>
    <p class="mb-4">Click on any of the recipes below to examine them</p>
    <!-- list of recipes here -->
</div>
```
2. Create a view in the `views.py` that will render the `recipes_list.html` template when the user visits the recipes list page. Pass the following list of recipes to the template as context:

```python
recipes = [
    {"name": "Spaghetti Carbonara", "description": "A classic Italian pasta dish.", "id": 1},
    {"name": "Chicken Tikka Masala", "description": "A popular Indian curry dish.", "id": 2},
    {"name": "Beef Stroganoff", "description": "A Russian dish with sautéed beef in a creamy sauce.", "id": 3},
]
```

3. Set up the URL routing so that when a user visits the URL `/recipes/` with the name `"recipes_list"`, they are directed to the recipes list view you created in the previous step.

4. Update the "recipes_list.html" template to include the following inside the "content" block:
```html
<ul class="list-disc pl-5">

    <li class="mb-2">
        <!-- you'll use a link later on for the detail view -->
        <a href="">
            <strong>
                <!-- Recipe name here -->
            </strong>
            <div>
                <!-- Recipe description here -->
            </div>
        </a>
    </li>

</ul>
```

5. In the "base_template.html" file update the navigation bar to include a link to the recipes list page using the jinja url template tag.

### Part 4: Detail Page

1. Create a new template called `recipe_detail.html` in the recipes app templates directory as discussed in the lecture, and extend the base template file created in the previous step.
- Update the "title" block to be "Recipe Detail"
- Update content block to include the following:
```html
<div class="max-w-2xl mx-auto">
    <h1 class="text-2xl font-bold mb-4">
        <!-- Recipe name here -->
    </h1>
    <p class="mb-4">
        <!-- Recipe description here -->
    </p>
    <h2 class="text-xl font-semibold mt-4">Instructions</h2>
    <div class="whitespace-pre-wrap"><!-- Recipe instructions here --></div>
</div>
```
2. Create a view in the `views.py` that will render the `recipe_detail.html` template when the user visits the recipe detail page. The view should accept a parameter for the recipe ID and use it to find the correct recipe from the list of recipes provided in Part 3. Pass the selected recipe to the template as context.
Here's the data again for reference:
```python
recipe_detail = {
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
```
3. Set up the URL routing so that when a user visits the URL `/recipes/<int:recipe_id>/` with the name `"recipe_detail"`, they are directed to the recipe detail view you created in the previous step.

4. Update the "recipes_list.html" template to make each recipe name a link to its corresponding detail page using the jinja url template tag. The link should pass the recipe ID to the detail view.

## Expected output

### Part 2: Creating the project and app.
The project should look like the image below:

![part_2](images/part_2.png)

### Part 3: Create the templates, urls and views for the home page.
When you visit the root URL of your project you should see the following:
![part_3](images/part_3.png)

### Part 4: Creating the urls and views for the recipes list page.
When you visit the URL `/recipes/` you should see the following:
![part_4](images/part_4.png)

### Flow of the application
The flow the application should be as follows:
![flow](images/assignment_flow.gif)

## Rubric

### 3 points - Part 1: Creating the project and app.

| Level                | Feedback Description                                                  |
| -------------------- | --------------------------------------------------------------------- |
| Excellent            | Tests pass, code is formatted correctly, and uses correct techniques. |
| Satisfactory         | Tests pass but code formatted incorrectly.                            |
| Incomplete/Incorrect | Tests don't pass but the program works somewhat.                      |
| Poor                 | Tests don't pass, program does not use best practices.                |
| Missing              | Broken/Missing/Way Off                                                |


### 8 points - Part 2: Create the templates, urls and views for the home page.

| Level                | Feedback Description                                                            |
| -------------------- | ------------------------------------------------------------------------------- |
| Excellent            | All cities and events added correctly and can be viewed in the admin interface. |
| Satisfactory         | Most cities and events added correctly, minor issues.                           |
| Incomplete/Incorrect | Some cities and events added, but several issues.                               |
| Poor                 | Few cities and events added, major issues.                                      |
| Missing              | No cities or events added.                                                      |


### 10 points - Part 3: Creating the urls and views for the recipes list page.
| Level                | Feedback Description                                |
| -------------------- | --------------------------------------------------- |
| Excellent            | All queries are correct and execute without errors. |
| Satisfactory         | Most queries are correct, minor issues.             |
| Incomplete/Incorrect | Some queries are correct, but several issues.       |
| Poor                 | Few queries are correct, major issues.              |
| Missing              | No queries are correct.                             |


### 8 points - Part 4: Detail Page
| Level                | Feedback Description                                |
| -------------------- | --------------------------------------------------- |
| Excellent            | All queries are correct and execute without errors. |
| Satisfactory         | Most queries are correct, minor issues.             |
| Incomplete/Incorrect | Some queries are correct, but several issues.       |
| Poor                 | Few queries are correct, major issues.              |
| Missing              | No queries are correct.                             |

## Academic Integrity Note.

You must demonstrate incremental development of your solution. This means that you must begin work on your solution as soon as possible and commit often to the assignment repository. Each commit must demonstrate functional improvements to the solution. Failure to show incremental work during the assignment period will result in loss of marks of up to 20%.

Additionally, you are encouraged to use external resources to help you learn what is needed for the assignment. However, if you submit code that differs greatly from what was demonstrated in class it must be documented (e.g. comments, citations, etc.) and you may be asked to provide a verbal explanation of how the code works to your instructor. Failure to explain any code you submitted will be considered as potential evidence of academic misconduct and may trigger an investigation, potentially resulting in further consequences.
