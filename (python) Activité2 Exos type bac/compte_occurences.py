# DEBUT

# Définir compte_occurence(caractere, mot):
#     apparition =0
#     pour chaque lettre i de mot:
#         Si caractère == i:
#             apparition <-- apparition +1
#         Fin Si
#     Fin Pour 
#     Retourner apparition

# FIN


def compte_occurence(carac, mot):
    apparition =0
    for i in mot:
        if carac == i:
            apparition+=1
    return apparition

print(compte_occurence("t", "tourette"))