Notes = [12,13,5,1,8,15,17,2,16]
def RetourneIndiceVal(val):
    index = -1
    for i in range(len(Notes)-1):
        if Notes[i] ==val:
            index= i
    if index >-1:
        print(index)
    else:
        print(-1)
RetourneIndiceVal(122)








# DEBUT

# Notes une liste d’entiers
# Définir RetourneIndiceVal()
# index = -1
# ValRecherchée  rep d’utilisateur
#     Pour i allant de 0 a longueur de Notes-1
#         si Notes[i] == ValRecherchée
#             index  i
#     si index > -1 :
# 	      afficher index
#    sinon :
#          afficher -1

# Appeler RetourneIndiceVal()
# FIN
