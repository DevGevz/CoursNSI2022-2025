Notes = [12,13,5,1,8,15,17,2,16]
def TrouveValeur(n):
    Found = False
    for i in range(len(Notes)):
        if Notes[i]==n:
            Found = True
    if Found == True:
        print("Valeur Trouvé")
    else:
        print('Valeur inexistante')
TrouveValeur(12)