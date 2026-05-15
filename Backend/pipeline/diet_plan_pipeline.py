def get_diet_plan(recommendation):

    plans = {

        "Low_Carb": {

            "Breakfast": [
                "Boiled Eggs",
                "Oats",
                "Black Coffee"
            ],

            "Lunch": [
                "Grilled Chicken",
                "Brown Rice",
                "Salad"
            ],

            "Dinner": [
                "Paneer",
                "Vegetables",
                "Soup"
            ],

            "Avoid": [
                "Sugar",
                "Cold Drinks",
                "Junk Food"
            ]
        },

        "High_Protein": {

            "Breakfast": [
                "Milk",
                "Banana",
                "Peanut Butter"
            ],

            "Lunch": [
                "Chicken",
                "Eggs",
                "Rice"
            ],

            "Dinner": [
                "Paneer",
                "Dal",
                "Chapati"
            ],

            "Avoid": [
                "Alcohol",
                "Processed Food"
            ]
        },

        "Balanced_Diet": {

            "Breakfast": [
                "Fruits",
                "Oats",
                "Milk"
            ],

            "Lunch": [
                "Rice",
                "Dal",
                "Vegetables"
            ],

            "Dinner": [
                "Salad",
                "Soup",
                "Chapati"
            ],

            "Avoid": [
                "Overeating",
                "Sugary Drinks"
            ]
        }
    }

    return plans.get(
        recommendation,
        {
            "message": "No diet plan found"
        }
    )