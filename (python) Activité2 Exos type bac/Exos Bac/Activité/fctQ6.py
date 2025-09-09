# DEBUT

# Définir Indice(element, tableau):
#     n <-- longueure de tableau
#     ListeI <-- liste vide
#     Trouvée <-- Faux
#     Pour chaque valeur d'indice i de tableau allant de 0 à n:
#         Si element == tableau[i]:
#             ListeI +=1
#             Trouvée <-- Vrai
#         Fin Si
#     Fin Pour
#     Si Trouvée == Vrai:
#         retourner ListeI[0]
#     Sinon Retourner None

# FIN

def Indice(el, tab):
    ListeI = []
    Trouvée = False
    for i in range(0,len(tab)):
        if el == tab[i]:
            Trouvée = True
            ListeI.append(i)
    if Trouvée==True:
        return ListeI[0]
    else:
        return None

print(Indice(4, [1,3,4, 4, 8, 9, 10, 4]))