import random

def generate_multiplier():
    r = random.random()

    if r < 0.55:
        return round(random.uniform(1.00, 1.50), 2)
    elif r < 0.80:
        return round(random.uniform(1.51, 2.00), 2)
    elif r < 0.95:
        return round(random.uniform(2.01, 5.00), 2)
    elif r < 0.99:
        return round(random.uniform(5.01, 20.00), 2)
    else:
        return round(random.uniform(20.00, 100.00), 2)

def analysis(multiplier):
    if multiplier < 1.5:
        return "⚠️ Risque élevé (petit multiplicateur)"
    elif multiplier < 2:
        return "✅ Zone modérée"
    elif multiplier < 5:
        return "🔥 Bon potentiel"
    else:
        return "🚀 Multiplicateur très rare"