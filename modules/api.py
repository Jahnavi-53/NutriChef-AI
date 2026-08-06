import requests

BASE_URL = "https://www.themealdb.com/api/json/v1/1"


def search_meals(ingredient):
    url = f"{BASE_URL}/filter.php?i={ingredient}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data.get("meals", [])

    except Exception as e:
        print(e)

    return []


def get_recipe_details(meal_id):
    url = f"{BASE_URL}/lookup.php?i={meal_id}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data["meals"]:
                return data["meals"][0]

    except Exception as e:
        print(e)

    return None