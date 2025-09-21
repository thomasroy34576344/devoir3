# Créateur : Thomas Roy
# Créé le 14 septembre 2025
# Programme qui calcul le % d'hommes et de femmes dans une foule

# CONSTANTES
# aucune

# VARIABLES
nb_hommes: int # sera demandé
nb_femmes: int # sera demandé
total: int  # de personnes, dans la foule en ce moment

# LIMITES
# - Si total = 0, le programme va planter.
# - Si l'utilisateur entre un texte au lieu d'un nombre, le programme va crasher.
# - Si on entre des nombres négatifs, le résultat n'aura pas de sens.
# - À cause de l'arrondissement, la somme peut donner 99% ou 101% au lieu de 100%.

# CODE
nb_hommes = int(input("Veuillez saisir le nombre d'hommes : "))
nb_femmes = int(input("Veuillez saisir le nombre d'femmes : "))
total = nb_hommes + nb_femmes

pourcentage_hommes = round(nb_hommes / total * 100)
pourcentage_femmes = round(nb_femmes / total * 100)

print("Il y a", pourcentage_hommes, "% d'hommes et",
      pourcentage_femmes, "% de femmes dans la foule.")

