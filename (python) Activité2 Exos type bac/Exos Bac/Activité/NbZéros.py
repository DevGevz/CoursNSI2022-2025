# DEBUT

# Définir zerosdans(nombre):
#     zeros <~~ 0
#     Tant que le reste du nombre divisé par 10 est égal à 0:
#         nombre <~~ nombre/10
#         zeros+=1
#     retourner zeros

# FIN
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("~~~~~~~~~~~~~~~~~~~~~~Version 1:~~~~~~~~~~~~~~~~~~~~~~")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

def zerosdans(nbr):
    zeros=0
    while nbr%10 ==0:
        nbr= nbr/10
        zeros+=1
    return zeros
print("-->",zerosdans(100000))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("~~~~~~~~~~~~~~~~~~~~~~Version 2:~~~~~~~~~~~~~~~~~~~~~~")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

def zerosdans(nbr):
    zeros=0
    while nbr%10 ==0:
        nbr/=10
        zeros+=1
    return zeros
print("-->",zerosdans(100000))