# DEBUT

# Définir denivele_positif(liste):
#     somme = 0
#     Pour chaque valeur i de liste:
#         somme <-- somme +i
#     Fin Pour
#     retourner ||somme||

# FIN

def denivele_positif(lst):
    somme = 0
    for i in lst:
        somme += abs(i)
    return somme

print(f"Le dénivelé totale est de: {denivele_positif([-56, 2, 87, -312, 56])}")