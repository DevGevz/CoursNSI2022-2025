Arbre= [15,[6,[3,[2,None, None],
            [4,None,None]],
                [7, None, [13, 9, None]]
            ],
            [18,[17, None, None], [20, None,None]
            ]
        ]

def ArbreInsertion(T, y):
    while T is not None:
        if y[0] < T[0]:
            if T[1] is None:
                T[1] = y
                return
            T = T[1]
        else:
            if T[2] is None:
                T[2] = y
                return
            T = T[2]
    return T

print("ORIGINAL: ",Arbre)

ArbreInsertion(Arbre, [5, None, None])

print("MODIFIE: ",Arbre)