# calorie_db.py

class CalorieDatabase:
    def __init__(self):
        # Expanded calorie DB with realistic average kcal values
        self.calories = {
            # 1. Bread
            "Bread": [
                {"item": "White Bread (1 slice)", "calories": 80},
                {"item": "Brown Bread (1 slice)", "calories": 75},
                {"item": "Bun", "calories": 120},
                {"item": "Toast", "calories": 85},
                {"item": "Garlic Bread (1 pc)", "calories": 150},
            ],

            # 2. Cake
            "Cake": [
                {"item": "Chocolate Cake (1 slice)", "calories": 350},
                {"item": "Vanilla Cake (1 slice)", "calories": 320},
                {"item": "Cheesecake (1 slice)", "calories": 410},
                {"item": "Cupcake", "calories": 250},
            ],

            # 3. Candy
            "Candy": [
                {"item": "Hard Candy (1 piece)", "calories": 20},
                {"item": "Gummy Candy (10 pcs)", "calories": 140},
                {"item": "Lollipop", "calories": 60},
                {"item": "Chocolate Candy", "calories": 80},
            ],

            # 4. Cereal
            "Cereal": [
                {"item": "Cornflakes (1 cup)", "calories": 100},
                {"item": "Choco Flakes (1 cup)", "calories": 145},
                {"item": "Oats (1 cup cooked)", "calories": 160},
                {"item": "Granola (1 cup)", "calories": 450},
            ],

            # 5. Cheese
            "Cheese": [
                {"item": "Cheddar (1 slice)", "calories": 113},
                {"item": "Mozzarella (1 slice)", "calories": 85},
                {"item": "Cream Cheese (1 tbsp)", "calories": 50},
                {"item": "Paneer (100g)", "calories": 265},
            ],

            # 6. Chocolate
            "Chocolate": [
                {"item": "Milk Chocolate (1 bar)", "calories": 235},
                {"item": "Dark Chocolate (1 bar)", "calories": 260},
                {"item": "Chocolate Chips (1 tbsp)", "calories": 70},
                {"item": "White Chocolate (1 bar)", "calories": 280},
            ],

            # 7. Egg
            "Egg": [
                {"item": "Boiled Egg", "calories": 78},
                {"item": "Fried Egg", "calories": 90},
                {"item": "Omelette (1)", "calories": 120},
                {"item": "Scrambled Eggs (1 serving)", "calories": 150},
            ],

            # 8. Fried Food
            "Fried": [
                {"item": "French Fries (medium)", "calories": 365},
                {"item": "Fried Chicken (1 pc)", "calories": 300},
                {"item": "Samosa", "calories": 130},
                {"item": "Pakora (100g)", "calories": 320},
            ],

            # 9. Fruit
            "Fruit": [
                {"item": "Apple (1)", "calories": 95},
                {"item": "Banana (1)", "calories": 105},
                {"item": "Mango (1)", "calories": 160},
                {"item": "Grapes (1 cup)", "calories": 104},
                {"item": "Orange (1)", "calories": 62},
            ],

            # 10. Meat
            "Meat": [
                {"item": "Chicken Breast (100g)", "calories": 165},
                {"item": "Beef (100g)", "calories": 250},
                {"item": "Mutton (100g)", "calories": 294},
                {"item": "Fish (100g)", "calories": 206},
            ],

            # 11. Side-dish
            "Side-dish": [
                {"item": "Salad Bowl", "calories": 90},
                {"item": "Mashed Potatoes (1 cup)", "calories": 214},
                {"item": "Vegetable Curry (1 bowl)", "calories": 180},
                {"item": "Soup (1 bowl)", "calories": 120},
            ],
        }

    def get_calories(self, class_name):
        """Returns average calories for predicted class."""
        items = self.calories.get(class_name)

        if not items:
            return {"food_name": class_name, "calories": 0}

        # Take average calories from the list
        avg_cal = sum(item['calories'] for item in items) // len(items)

        return {
            "food_name": class_name,
            "calories": avg_cal,
            "items": items
        }
