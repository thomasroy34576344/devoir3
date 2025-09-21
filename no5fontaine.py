# Créateur : Thomas Roy
# Créé le 21 septembre 2025
# No 3.5 Fontaine
# Programme qui sert à la construction d'un sentier circulaire autour d'une fontaine
# Sert à déterminer la largeur possible du sentier avec une quantité donnée d'asphalte

import math # pour π et la racine carrée

# CONSTANTES
RAYON_FONTAINE_M = 1.0  # (m) rayon de la fontaine
LARGEUR_SENTIER_IDEAL_M = 2.0  # (m) largeur idéale souhaitée du sentier

# VARIABLES
quantite_asphalte_disponible_m2: float  # l'entrée de l'utilisateur
aire_fontaine_m2: float  # aire de la fontaine seule
aire_totale_possible_m2: float  # aire fontaine + asphalte disponible
rayon_exterieur_possible_m: float  # rayon extérieur réalisable
largeur_sentier_possible_m: float  # largeur de sentier réalisable

rayon_exterieur_ideal_m: float  # rayon extérieur idéal
aire_totale_ideal_m2: float  # aire totale cible (fontaine + sentier idéal)
aire_sentier_ideal_m2:float  # aire requise pour sentier idéal
ecart_asphalte_m2: float  # différence entre disponible et requis

# CODE
quantite_asphalte_disponible_m2 = float(input("Quantité d'asphalte disponible (m²) : "))

aire_fontaine_m2 = math.pi * (RAYON_FONTAINE_M ** 2)
aire_totale_possible_m2 = aire_fontaine_m2 + quantite_asphalte_disponible_m2
rayon_exterieur_possible_m = math.sqrt(aire_totale_possible_m2 / math.pi)
largeur_sentier_possible_m = rayon_exterieur_possible_m - RAYON_FONTAINE_M

rayon_exterieur_ideal_m = RAYON_FONTAINE_M + LARGEUR_SENTIER_IDEAL_M
aire_totale_ideal_m2 = math.pi * (rayon_exterieur_ideal_m ** 2)
aire_sentier_ideal_m2 = aire_totale_ideal_m2 - aire_fontaine_m2
ecart_asphalte_m2 = quantite_asphalte_disponible_m2 - aire_sentier_ideal_m2

# AFFICHAGE
print("\n--- Résultats ---")
print(f"Aire de la fontaine: {aire_fontaine_m2:.2f} m² ")
print(f"Largeur du sentier possible : {largeur_sentier_possible_m:.2f} m")

if ecart_asphalte_m2 == 0:
    print("Pile parfait: l'asphalte est exactement ce qu'il faut.")
elif ecart_asphalte_m2 > 0:
    print(f"Il restera {ecart_asphalte_m2:.2f} m2 d'asphalte après le sentier idéal.")
else:
    print(f"Il manque {ecart_asphalte_m2:.2f} m2 d<asphalte pour construire le sentier idéal.")