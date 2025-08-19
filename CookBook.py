import math

def scale(amount, base_servings, servings):
    return round(amount * servings / base_servings, 2)

def show_ingredients(servings=2):
    base = 2  # base recipe for 2 servings
    ing = {
        "Rice (cups)": 1.5,
        "Butter / Oil (tbsp)": 3,
        "Chicken pieces (grams)": 400,
        "Salt (tsp)": 1.5,
        "Chili powder (tsp)": 1,
        "Masala powder (tsp)": 1,
        "Curd / Yogurt (tbsp)": 3,
        "Onion (chopped)": 1,
        "Tomato (chopped)": 1,
        "Green chili": 2,
        "Ginger-garlic paste (tbsp)": 1.5,
        "Dry red chili": 1,
        "Bay leaf": 1,
        "Fresh herbs (mint/coriander)": "a handful",
        "Biryani masala (tsp)": 1,
        "Ghee (tbsp)": 1,
        "Water (cups)": 2.5,
        "Lemon": 1
    }

    print(f"\n--> Servings: {servings} people\n\nIngredients:")
    for k, v in ing.items():
        val = v if isinstance(v, str) else scale(v, base, servings)
        print(f" - {k}: {val}")

def steps():
    s = [
        "1) Wash and soak the rice for 20 minutes.",
        "2) In a large pan, heat butter/oil and fry onions until golden brown.",
        "3) Add ginger-garlic paste and green chili, sauté for 1 minute.",
        "4) Add chicken pieces, salt, masala powder, and chili powder. Fry for 6-8 minutes until chicken turns light brown.",
        "5) Add tomatoes and curd, cook for 5-7 minutes. Add little water if needed.",
        "6) In another pot, cook soaked rice until 70% done, then drain.",
        "7) In a large pot or pressure cooker, layer some ghee/oil at the bottom, sprinkle biryani masala, mint/coriander leaves, and lemon juice. Spread the chicken masala mixture over it.",
        "8) Add rice evenly on top. Garnish with remaining mint/coriander and drizzle ghee on top.",
        "9) Cover tightly and cook on very low heat (dum) for 20-25 minutes (or 10-12 minutes if using a pressure cooker without whistle).",
        "10) After cooking, rest for 5 minutes before serving. Avoid stirring too much to keep layers intact."
    ]
    for step in s:
        print("\n" + step)

def main():
    print("Chicken Biryani Recipe — Terminal Interactive Script\n")
    try:
        servings = int(input("How many servings do you want? (default 2): ") or "2")
        if servings <= 0:
            servings = 2
    except ValueError:
        servings = 2

    show_ingredients(servings)

    cont = input("\nPress 'y' to view cooking steps: ").lower()
    if cont == 'y':
        steps()
    else:
        print("\nAlright! Run the script again if you need the steps.")

if __name__ == "__main__":
    main()
