#DEBUT
#   Definir fonction Recherche_Nombre_Feuilles(a)
#       si a == None:
#           retourner 0
#       Fin si
#       sinon:
#           si a[1]== None et a[2]== None:
#               retourner 1
#           Fin si
#           retourner Recherche_Nombre_Feuilles(a[1]) + Recherche_Nombre_Feuilles(a[2])
#       Fin sinon
#FIN
Arbre = [2,(1,(0,None,None),None),(5,(4,(3,None,None),None),
(12,(9,(8,(6,None,(7,None,None)),None),
(10,None,(11,None,None))),(13,None,(14,None,(18,(17,(15,None,(16,None,None)),
None),(19,None,None))))))]

def RechercheNombreFeuilles(a):
    if a== None:
        return 0
    else:
        if a[1]== None and a[2]== None:
            return 1
        return RechercheNombreFeuilles(a[1]) + RechercheNombreFeuilles(a[2])

print(RechercheNombreFeuilles(Arbre))