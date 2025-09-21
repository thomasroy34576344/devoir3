# Créateur : Thomas Roy
# Créé le 21 septembre 2025
# No 3.1 Banque
# Programme qui sert à déterminer si on accorde un prêt ou non

# CONSTANTES
# le salaire annuellement doit être ce
# nb de fois plus grand que le prix de la maison convoité
# pour qu'on accorde le prêt
RATIO_SALAIRE_CONDITION_PRÊT = 5

# VARIABLES
salaire: int  # de l'emprunteur, sera demandé
prix: int  # de la maison, sera demandé

# CODE
prix = int(input("Veuillez saisir le prix de la maison  :"))
salaire = int(input("Veuillez saisir le salaire de l'emprunteur  :"))

pret_accorde: bool = (salaire * RATIO_SALAIRE_CONDITION_PRÊT >= prix)

salaire_minimum = prix / RATIO_SALAIRE_CONDITION_PRÊT
prix_maison_max = salaire * RATIO_SALAIRE_CONDITION_PRÊT

if pret_accorde:
    print("Le prêt est accordé.")
else:
    print("Désolé, le prêt est refusé")
    print("L'emprunteur devrait gagner au minimum :", salaire_minimum)
    print("pour qu'on puisse accorder.")
    print("Le client peut se permettre une maison de ",
          prix_maison_max, "$ au maximum.")
