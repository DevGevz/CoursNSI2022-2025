Arbre= [15,[6,[3,[2,None, None],
            [4,None,None]],
                [7, None, [13, 9, None]]
            ],
            [18,[17, None, None], [20, None,None]
            ]
        ]


def ArbreInsertionReccur(T, y):
    if T == None:
        return y
    else:
        if y[0]< T[0]:
            T[1]= ArbreInsertionReccur(T[1], y)
        else:
            T[2]=ArbreInsertionReccur(T[2], y)
        return T

print("ORIGINAL: ",Arbre)

ArbreInsertionReccur(Arbre, [5, None, None])

print("MODIFIE: ",Arbre)