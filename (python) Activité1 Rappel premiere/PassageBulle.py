lst = [12,13,5,1,8,15,17,2,16, 0]

def PassageBulle(Notes, IndexMax):
    Triee= True
    for i in range(0, IndexMax):
        if Notes[i]> Notes[i+1]:
            aux= Notes[i]
            Notes[i] = Notes[i+1]
            Notes[i+1] = aux
            Triee = False
    return Triee

print(lst)
print(PassageBulle(lst, len(lst)-1))
print(lst)