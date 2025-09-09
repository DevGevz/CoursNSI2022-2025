Arbre= [15,[6,[3,[2,None, None], [4,None,None]],[7, None, [13, [9, None, None], None]]],[18,[17, None, None], [20, None,None]]]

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
        
def rechercheNoeudMax(a):
    if a == []:
        return None
    elif a[1]== None:
        return a[0]
    else:
        return rechercheNoeudMax(a[2])

def supressionNoeud(a, x):
        print(a[0])
        if a==None:
            return None
        if a[0]==x[0]:
            if a[1]==None and a[2]==None:
                return None
            elif (a[1] == None and a[2] != None):
                    return a[2]
            elif (a[1]!=None and a[2]==None):
                return a[1]
            else:
                val= rechercheNoeudMax(a[1])
                return [val] + [supressionNoeud(a[1], val)] + [a[2]]
        elif a[0]>x[0]:
            print("Passed HERE (1)")
            return [a[0]] + [supressionNoeud(a[1], x)] + [a[2]]
        else:
            return [a[0]]+[a[1]] + [supressionNoeud(a[2], x)]

print(supressionNoeud(Arbre, [6, None, None]))

