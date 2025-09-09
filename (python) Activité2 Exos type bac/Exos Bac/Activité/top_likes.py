# DEBUT

# Définir top_likes(likes):

tab = []
def makeVar(le, val):
    mon_tuple = (le, val)
    tab.append(mon_tuple)
    return tab

lettres = "abcdefghijklmnopqrstuvwxyz"

for i in range(0, len(lettres)):
    makeVar(lettres[i], i)
    # print(makeVar(lettres[i], i))











likes = {"ada":231, "bob":202}

def top_likes(likes):
    tout = likes.items()
    max = 0
    print("max actuel",max)
    for éléments in tout:
        if éléments[1]> max:
            max = éléments[1]
            nom = éléments[0]
        print("max actuel",max, nom)




top_likes(likes)