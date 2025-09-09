Notes = [12,13,5,1,8,15,17,2,16]
def RetourneVal():
    val= int(input("Quelle valeur est à trouvé ? entre 0 et 20"))
    if val > 20:
        print("fin de programme")
    else:
        index = -1
        for i in range(len(Notes)-1):
            if Notes[i] ==val:
                index= i
        if index >-1:
            print(index)
        else:
            print(-1)
RetourneVal()




# DEBUT

# Notes une liste d’entiers
# Définir RetourneIndiceVal()
# Val  rep d’utilisateur
# si val <20 :
# 	Afficher fin de programme
# sinon :
# 	index = -1
# 	ValRecherchée  rep d’utilisateur
#     	Pour i allant de 0 a longueur de Notes-1
#         		si Notes[i] == ValRecherchée
#             		index  i
#    	 si index > -1 :
#         		afficher index
#   	 sinon :
#          		afficher -1

# Appeler RetourneIndiceVal()
# FIN
