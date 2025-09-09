Arbre = [15,[6,[3,[2,None,None],[4,None,None]],[7,None,[13,[9,None,None],None]]],[18,[17,None,None],[20,None,None]]]

def trouve(a, x):
    if a == None:
        return False
    else:
        if a[0] == x:
            return True
        elif x > a[0]:
            return trouve(a[2], x)
        else:
            return trouve(a[1], x)

def minimum(a): 
    if a[1]==None:
        return a[0]
    else:
        return minimum(a[1])

def maximum(a):
    if a[2]== None:
        return a[0]
    else:
        return maximum(a[2])

def insertion(a, x):
    while a != None:
        arb= a
        if x< arb[0]:
            a= arb[1]
        else:
            a = arb[2]
        print(a)
        print(arb)
    if x < arb[0]:
        arb[1]= [x, None, None]
    else:
        arb[2]= [x, None, None]
    return arb

def insertionRecc(a, x):
    if a == None:
        return x
    else:
        if x[0] == a[0]:
            return [a[0], a[1], a[2]]
        elif x[0]> a[0]:
            return [a[0], a[1], insertionRecc(a[2], x)]
        else:
            return [a[0], insertionRecc(a[1], x), a[2]]

def i(a, x):
    if a == None:
        return x
    else:
        if a[0]== x[0]:
            return [a[0], a[1], a[2]]
        elif x[0]> a[0]:
            return [a[0], a[1], i(a[2], x)]
        else:
            return [a[0], i(a[1], x), a[2]]

def est_vide(a):
    if a == None:
        return True
    else:
        return False

# def supp(a, x):
#     if est_vide(a): return None
#     else: 
#         y, u, v = a, a[1], a[2]
#         if x < y: return[y, supp(u, x), v]
#         elif x > y: return[y, u, supp(v, x)]
#         elif est_vide(v): return u
#         elif est_vide(u): return v
#         else:
#             m = minimum(v)
#             return [m, u, supp(v, m)]
        
# print("Suppression de 9", supp(Arbre, 9))

def taille(a):
    if a == None:
        return 0
    else:
         return 1 + taille(a[1]) + taille(a[2])

def Hauteur(a):
    if a == None:
        return 0
    else:
        return 1 + max(Hauteur(a[1]),Hauteur(a[2]))

def recherche(a, x):
    if est_vide(a): return False
    else:
        if x[0]== a[0]:
            return True
        elif x[0]> a[0]:
            return recherche(a[2], x)
        else:
            return recherche(a[1], x)
    
def Comptefeuille(a):
    if est_vide(a): return 0
    else:
        if a[1]== None and a[2]== None:
            return 1
        else:
            return Comptefeuille(a[1]) + Comptefeuille(a[2])
        
        
print("6 est-il dans l'arbre ?", trouve(Arbre, 6))
print("Quel est le minimum de l'arbre ?",minimum(Arbre))
print("Quel est le maximum de l'arbre ?",maximum(Arbre))
print("RES",insertion(Arbre, 21))
print("Insertion de 21 dans l'arbre :",insertionRecc(Arbre, [21, None, None]))
print("Insertion (i) de 25 dans l'arbre", i(Arbre, [25, None, None]))
print("L'arbre est-il vide? ", est_vide(Arbre))
print("taille de l'arbre:",taille(Arbre))
print("Hauter de l'arbre:",Hauteur(Arbre))
print("_____________Arbre avant recherche_____________")
print(Arbre)
print("25 est-il dans l'arbre? :",recherche(Arbre, [25, None, None]))
print("Combien de feuilles dans l'arbre :",Comptefeuille(Arbre))