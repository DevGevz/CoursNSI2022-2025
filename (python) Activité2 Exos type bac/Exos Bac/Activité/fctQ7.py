# DEBUT

# Définir dentiste(texte):
#     VOYELLES <-- ['a', 'e', 'i', 'o', 'u', 'y']
#     Ftexte <-- ""
#     Pour chaque lettre i de texte:
#         Si i est compris dans VOYELLES
#             Ftexte += i
#         Fin Si
#     Fin Pour
#     retourner Ftexte
# FIN

def dentiste(txt):
    voy = ['a', 'e', 'i', 'o', 'u', 'y']
    Ftxt = ""
    for i in txt:
        if i in voy:
            Ftxt+=i
    return Ftxt
print(dentiste('baratin'))

def dentistev2(txt):
    voy = ['a', 'e', 'i', 'o', 'u', 'y']
    texte = ""
    for i in txt:
        for j in voy:
            if i==j:
                texte+=i
    return texte
print(dentistev2('baratin'))