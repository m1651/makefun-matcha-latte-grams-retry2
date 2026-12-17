import os

RECIPE = """Perfect Iced Matcha Latte
2g ceremonial matcha, sifted
60g water at 75°C
150g cold milk (whole or oat)
10g honey or sugar
120g ice

Whisk matcha and water in a bowl in a fast W motion for 30 seconds, until smooth and frothy. Stir in sweetener while warm so it dissolves. Fill a glass with ice, add milk, then pour matcha slowly over a spoon for clean layers. Stir and drink.
Tip: Keep water at 75°C; hotter water makes matcha bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
