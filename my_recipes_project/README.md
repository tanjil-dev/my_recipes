# My Recipes Project

This is a simple Django project for managing recipes.

## Getting Started

Follow these instructions to get the project up and running on your local machine.

### Prerequisites

- Python 3.x
- Git

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/tanjil-dev/my_recipes.git
    cd my_recipes
    ```

2.  **Create and activate a virtual environment:**

    - On macOS and Linux:

      ```bash
      python3 -m venv venv
      source venv/bin/activate
      ```

    - On Windows:

      ```bash
      python -m venv venv
      .\venv\Scripts\activate
      ```

3.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Navigate to the project directory and run migrations:**

    ```bash
    cd my_recipes_project
    python manage.py migrate
    ```

5.  **Run the development server:**

    ```bash
    python manage.py runserver
    ```

The application will be available at `http://127.0.0.1:8000/`.
