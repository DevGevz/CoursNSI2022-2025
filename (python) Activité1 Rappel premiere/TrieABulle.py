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

def TriBulle(Notes):
    Imax = len(Notes)-1
    Triee = False
    while Triee == False and Imax > 1:
        Triee = PassageBulle(Notes, Imax)
        PassageBulle(lst, len(lst)-1)
        Imax -= 1

#Verison imparfaite:
    # count = 1
    # for i in range(0, len(Notes)-count):
    #     print(PassageBulle(lst, len(lst)-1))
    #     count+=1
print(lst)
TriBulle(lst)
print(lst)