Arbre = [2,(1,(0,None,None),None),(5,(4,(3,None,None),None),
(12,(9,(8,(6,None,(7,None,None)),None),
(10,None,(11,None,None))),(13,None,(14,None,(18,(17,(15,None,(16,None,None)),
None),(19,None,None))))))]

def TailleArbre(a):
    if a[0] == None:
        return 0
    else:
        return 1 + TailleArbre(a[1])+ TailleArbre(a[2])
    
print(TailleArbre(Arbre))