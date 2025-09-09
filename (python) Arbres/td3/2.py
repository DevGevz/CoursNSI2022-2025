Arbre= [15,[6,[3,[2,None, None],
            [4,None,None]],
                [7, None, [13, 9, None]]
            ],
            [18,[17, None, None], [20, None,None]
            ]
        ]
def rechercheNoeud(a, x):
    if a== None:
        return False
    else:
        if a[0]==x:
            return True
        elif x >a[0]:
            return rechercheNoeud(a[2], x)
        else:
            return rechercheNoeud(a[1], x)
print(rechercheNoeud(Arbre, 6))