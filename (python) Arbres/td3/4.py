# DEBUT
#     Définir fonction rechercheNoeudMin(a)
#         si a vide:
#             retourner None
#         si valeur n'a pas d'enfants:
#             retourner valeur
#         Fin si
#         sinon:
#             retourner rechercheNoeud(a.droite)
#         Fin sinon
# FIN

Arbre= [15,[6,[3,[2,None, None],
            [4,None,None]],
                [7, None, [13, 9, None]]
            ],
            [18,[17, None, None], [20, None,None]
            ]
        ]

def rechercheNoeudMax(a):
    if a == []:
        return None
    elif a[1]== None:
        return a[0]
    else:
        return rechercheNoeudMax(a[2])
    
print(rechercheNoeudMax(Arbre))