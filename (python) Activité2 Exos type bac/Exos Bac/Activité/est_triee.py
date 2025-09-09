# DEBUT

# définir est_trie(tableau):
#     Triee <-- Faux
#     count <--0
#     n <-- len(tableau)-1
#     Pour chaque valeur i de tableau allant de 0 à n:
#         Si tableau[i] < tableau[i+1]:
#             count +=1
#         Fin Si
#     Fin Pour
#     Si count == n:
#         Triee <-- Vrai
#     sinon:
#         Triee<-- Faux
#     retourner Triee

# FIN

def est_trie(tab):
    Triee = False
    count =0
    n= len(tab)-1
    for i in range(0, n):
        if tab[i] < tab[i+1]:
            count+=1
    if count ==n:
        Triee = True
    else:
        Triee= False
    return Triee

print(est_trie([1,6,3,4]))