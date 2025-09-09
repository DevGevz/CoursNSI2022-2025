# DEBUT

# Définir dernier_occurence(tableau, cible):
#     Icible <-- 0
#     Trouvé <-- Faux
#     pour chaque valeur d'index i de tableau allant de 0 à longueure de tableau -1:
#         Si cible == tableau[i]:
#             Icible <-- i
#             Trouvé <-- Vrai
#         Fin Si
#     Fin Pour
#     Si Trouvé == Vrai:
#         Retourner ICible
#     Sinon Retourner longuere de tableau

# FIN


def derniere_occurence(tab, cible):
    Icible = 0
    Trouvée = False
    for i in range(0, len(tab)-1):
        if cible == tab[i]:
            Icible = i
            Trouvée = True
    if Trouvée == True:
        a = f"Trouvé en: {Icible}"
        return a
    else:
        b= f"Longueure du tableau: {len(tab)}"
        return b

print(derniere_occurence([6,2,6,7,6,8], 9))