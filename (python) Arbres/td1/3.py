Arbre = [2,(1,(0,None,None),None),(5,(4,(3,None,None),None),
(12,(9,(8,(6,None,(7,None,None)),None),
(10,None,(11,None,None))),(13,None,(14,None,(18,(17,(15,None,(16,None,None)),
None),(19,None,None))))))]

def maximum(a, b):
    maxi = a
    if b>a:
        maxi= b
    return maxi

def HauteurArbre(a):
    if a == None:
        return 0
    else:
        return 1 + maximum(HauteurArbre(a[1]), HauteurArbre(a[2]))
    
print(HauteurArbre(Arbre))