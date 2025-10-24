# -*- coding: utf-8 -*-
"""
Created on Fri Oct 24 11:00:33 2025

@author: Yusuke urameshi
"""

def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discounted_price = price * (1 - discount_percent / 100)
        return discounted_price
    else:
        return price
# Demande des entrées utilisateur
try:
    price = float(input("Entrez le prix d'origine de l'article : "))
    discount_percent = float(input("Entrez le pourcentage de remise : "))

    # Calcul du prix final
    final_price = calculate_discount(price, discount_percent)

    # Affichage du résultat
    if discount_percent >= 20:
        print(f"Remise appliquée ! Le prix final est de {final_price:.2f} €.")
    else:
        print(f"Remise insuffisante. Le prix reste à {price:.2f} €.")
except ValueError:
    print("Veuillez entrer des valeurs numériques valides.")
