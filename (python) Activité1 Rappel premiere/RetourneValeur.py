Notes = [12,13,5,1,8,15,17,2,16]
def RetourneVal(val):
    Trouvée = False
    for i in Notes:
        if i ==val:
            Trouvée=True
    if Trouvée == True:
        print(val)
    else:
        print(-1)
RetourneVal(122)










# DEBUT

# Définir Notes
# Définir RetourneVal
# Trouvée  Faux
# Définir la ValeurRecherchée sur rep d’utilisateur
#     Pour chaque valeur de Notes
#         	Si la valeur est égal à la ValeurRecherchée:
#            	 Trouvée  Vrai
# Si Trouvée == Vrai :
# 	Afficher ValeurRecherchée
# Sinon
# Afficher -1
# Appeler RetourneVal()
