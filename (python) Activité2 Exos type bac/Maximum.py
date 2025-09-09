# DEBUT

# Définir Maximum(Nombres):
#     maxvalue <-- Nombres[0]
#     pour chaque valeur i de Nombres:
#         Si i > maxvalue:
#             maxvalue <-- i
#         Fin Si
#     Fin Pour
#     Retourner maxvalue

# FIN

def Maximum(Nombres):
    maxval = Nombres[0]
    for i in Nombres:
        if i > maxval:
            maxval =i
    return maxval

print('La valeur maximale est: ',Maximum([98, 12, 104, 23, 131, 91]))