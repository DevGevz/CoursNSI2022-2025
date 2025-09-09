# Arbre = [2,[1,[0,None,None],None],[5,[4,[3,None,None],None],
# [12,[9,[8,[6,None,[7,None,None]],None],
# [10,None,[11,None,None]]],[13,None,[14,None,[18,[17,[15,None,[16,None,None]],
# None],[19,None,None]]]]]]]

Arbre= [15,[6,[3,[2,None, None], [4,None,None]], [7, None, [13, 9, None]]], [18,[17, None, None], [20, None,None]]]



def creer_file_vide(n):
    F = [None]* (n+3)
    F[0] = 3
    F[1] = 3
    F[2]= 0
    return F

def enfiler(val, F):
    if F[2]==len(F)-3:
        print("file pleine")
    else:
        F[F[1]] = val
        F[2]+=1
        if F[1]< len(F)-1:
            F[1]+=1
        else:
            F[1]=3
    return F

def defiler(F):
    el = None
    if F[2]<1:
        print("file vide")
    else:
        el = F[F[0]]
        F[2]-=1
    if F[0]<len(F)-1:
        F[0]+=1
    else:
        F[0]=3
    return el

def fileVide(f):
    return f[2]<=0


def parcoursLargeur(a):
    f = creer_file_vide(99)
    enfiler(a, f)
    while not fileVide(f):
        a=defiler(f)
        if type(a)== int:
            print(a, end=" ")
        else:
            print(a[0],end=", ")
            if a[1] is not None:
                enfiler(a[1], f)
                # print(a[1])
            if a[2] is not None:
                enfiler(a[2], f)
                # print(a[2])

parcoursLargeur(Arbre)