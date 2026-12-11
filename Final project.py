import tkinter as tk
from tkinter import ttk

# create the window :
root = tk.Tk()
root.title("Recipe cost calculator & Pricing management tool")
root.geometry("750x650")

lbl_title = tk.Label(
    root,
    text="🍰 Calculate your prices easily!",
    font=("Arial", 18, "bold"),
    fg="forest green",)

lbl_subtitle = tk.Label(
    root,
    text="Choose your ingredients",
    font=("Arial", 16, "bold"),
    fg="Red",
)
lbl_title.pack(pady=15)
lbl_subtitle.pack(pady=5)

#recepie name 

recipe_name = tk.Frame(root)
recipe_name.pack(padx=20, pady=(15,5))
tk.Label (recipe_name, text = 'Recipe name : ', font="Arial", fg="blue").pack(side="left", padx=(10,5))
entry_recipe = tk.Entry(recipe_name, width = 30)
entry_recipe.pack()

nb_biscuits_frame = tk.Frame(root)
nb_biscuits_frame.pack(padx=20, pady=(10, 5))

tk.Label(nb_biscuits_frame, text="Units :", font=("Arial", 10)).pack(side="left", padx=(0, 4))
entry_nb_biscuits = tk.Entry(nb_biscuits_frame, width=8, font=("Arial", 10))
entry_nb_biscuits.insert(0, "1")
entry_nb_biscuits.pack(side="left", padx=(0, 15))

tk.Label(nb_biscuits_frame, text="Margin (%) :", font=("Arial", 10)).pack(side="left", padx=(0, 4))
entry_margin = tk.Entry(nb_biscuits_frame, width=8, font=("Arial", 10))
entry_margin.insert(0, "0")
entry_margin.pack(side="left")

# nom des colonnes
column_name_frame = tk.Frame(root)
column_name_frame.pack(padx=20, pady=(10, 2), anchor="w")

tk.Label(column_name_frame, text="Ingredient", width=22, font=("Arial", 10, "bold"), anchor="w").pack(side="left", padx=10)
tk.Label(column_name_frame, text="Quantity", width=10, font=("Arial", 10, "bold")).pack(side="left", padx=5)
tk.Label(column_name_frame, text="Unit", width=7, font=("Arial", 10, "bold")).pack(side="left", padx=5)
tk.Label(column_name_frame, text="Price", width=10, font=("Arial", 10, "bold")).pack(side="left", padx=5)

lines_container = tk.Frame(root)
lines_container.pack(padx=20, pady=5, anchor="w")

# Lister les ingrédients : nom (prix d'achat, unité, quantité d'achat)
ingredients = {
    "Flour": (90, "g", 1000.0),
    "Sugar": (95, "g", 1000.0),
    "Butter": (1450, "g", 1000.0),
    "Egg": (25, "unité", 1.0),
    "Milk": (100, "ml", 1000.0),
    "Chocolate": (2400, "g", 1000.0),}

lines = []

# choisir l'unité en fonction de l'ingrédient
def update_unit(event=None):
    for drop_box, enter_quantity, unit_ingredients, price_ingredients in lines:
        chosen = drop_box.get()

        if chosen == "Egg":
            unit_ingredients.config(text="unit")
        elif chosen in ingredients:
            price_buy, unit, qty_buy = ingredients[chosen]
            unit_ingredients.config(text=unit)
        else:
            unit_ingredients.config(text="")


# définir le calcul

Maindoeuvre_temps = 4.0 #mo = main d'oeuvre
MO_TAUX_HORAIRE = 150.0
MO_charges = 45

FRAIS_FIXES = 110.0       # ex. énergie + entretien + petit emballage
FRAIS_POURCENTAGE = 15.0  # ex. % sur (matières premières + main d'œuvre)


def calculator(event=None):
    update_unit()
    total = 0.0

    for drop_box, enter_quantity, unit_ingredients, price_ingredients in lines:
        chosen = drop_box.get()

        if chosen not in ingredients:
            price_ingredients.config(text="0.00 da")
        else:
            price_buy, unit, qty_buy = ingredients[chosen]
            quantity_used = float(enter_quantity.get() or 0)
            line_price = (quantity_used / qty_buy) * price_buy
            price_ingredients.config(text=f"{line_price:.2f}", fg="forest green")
            total += line_price

    # Calculs en arrière-plan
    cout_mo = Maindoeuvre_temps * MO_TAUX_HORAIRE * (1 + MO_charges / 100)
    cout_direct = total + cout_mo
    frais_caches = FRAIS_FIXES + (cout_direct * FRAIS_POURCENTAGE / 100)
    cout_total = cout_direct + frais_caches

    nb_units = float(entry_nb_biscuits.get() or 1)
    if nb_units <= 0:
        nb_units = 1.0

    margin = float(entry_margin.get() or 0)

    cout_unitaire = cout_total / nb_units
    prix_avec_marge = cout_total * (1 + margin / 100)

    lbl_total.config(
        text=(
            f"Total : {cout_total:.2f} da | "
            f"Unitaire : {cout_unitaire:.2f} da | "
            f"Avec marge : {prix_avec_marge:.2f} da"
        )
    )



# ajouter un ingrédient avec liste à dérouler dropbox
def add_ingredient():
    ingredient_line = tk.Frame(lines_container)
    ingredient_line.pack(pady=5, anchor="w")

    drop_box = ttk.Combobox(
        ingredient_line,
        values=list(ingredients.keys()),
        state="readonly",
        width=20,
        font=("Arial", 10),
    )
    drop_box.set("Select the ingredient")
    drop_box.pack(side="left", padx=10)

    enter_quantity = tk.Entry(ingredient_line, width=10, font=("Arial", 10))
    enter_quantity.insert(0, "")
    enter_quantity.pack(side="left", padx=5)

    unit_ingredients = tk.Label(ingredient_line, text="", width=7, font=("Arial", 10))
    unit_ingredients.pack(side="left", padx=5)

    price_ingredients = tk.Label(ingredient_line, text="0.00", width=10, font=("Arial", 10, "bold")
)
    price_ingredients.pack(side="left", padx=5)

    drop_box.bind("<<ComboboxSelected>>", calculator)
    enter_quantity.bind("<KeyRelease>", calculator)

    lines.append((drop_box, enter_quantity, unit_ingredients, price_ingredients))
    calculator()


bottom_frame = tk.Frame(root)
bottom_frame.pack(fill="x", padx=30, pady=20)

btn_add = tk.Button(
    bottom_frame,
    text="+ Add ingredient",
    font=("Arial", 10, "bold"),
    command=add_ingredient,
)
btn_add.pack(side="left", padx=(0,10))



lbl_total = tk.Label(
    root,
    text="Total : 0.00 da",
    font=("Arial", 11, "bold"),
    fg="forest green",
    anchor="w",
)
lbl_total.pack(fill="x", padx=25, pady=(4, 15))

import csv
from tkinter import filedialog, messagebox

def save_recipe ():
    recipe_name= entry_recipe.get()

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        initialfile=f"{recipe_name}.csv",
        filetypes= [("Fichier csv","*.csv")],
    )
    if not file_path:
        return
        
    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        writer.writerow(["Recette", recipe_name])
        writer.writerow([])
        writer.writerow(["Ingredient", "Quantity", "Unit", "Price"])

        for drop_box, enter_quantity, unit_ingredients, price_ingredients in lines:
            chosen = drop_box.get()
            if chosen in ingredients:
                qty = enter_quantity.get().strip()
                unit = unit_ingredients.cget("text")
                price = price_ingredients.cget("text")
                writer.writerow([chosen, qty, unit, price])

        
        writer.writerow([])
        writer.writerow(["", "", "TOTAL", lbl_total.cget("text")])

    messagebox.showinfo("Saved", f"Recette enregistrée dans :\n{file_path}")

btn_save = tk.Button(
    bottom_frame,
    text="Save the recipe",
    font=("Arial", 10, "bold"),
    command=save_recipe,
)
btn_save.pack(side="left")





add_ingredient()
root.mainloop()