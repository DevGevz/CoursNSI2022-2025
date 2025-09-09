Notes = [12,13,5,1,8,15,17,2,16]


def triListeReduction(Notes):
    copylst = list.copy(Notes)
    LstTriee = []
    while len(copylst)>0:
        Imin = 0
        Min = copylst[0]
        for i in range(0, len(copylst)-1):
            if copylst[i] < Min:
                Min = copylst[i]
                Imin = i

        LstTriee.append(Min)
        del (copylst[Imin])

    return LstTriee
                
print(triListeReduction([12,13,5,1,8,15,17,2,16]))

    

