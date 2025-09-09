magasin = {"Sabre laser" : 229.0, "Etoile ninja" : 29.95, "Cape" : 75.0, "Baguette" : 35.0,
 "Chapeau" : 12.0, "Bandeau" : 12.0, "Balai" : 130.0}

budget = 30

def Pouvoir_Achat(Shop, budget):

################# Façon n°1 ################

    Achats_possibles = {}
    for cle, valeur in Shop.items():
        if valeur <= budget:
            Achats_possibles[cle] = valeur 
    return Achats_possibles

################# Façon n°2 ################

    # Achats_possibles = {}
    # for cle, valeur in Shop.items():
    #     if valeur <= budget:
    #         quantite = 0
    #         while (quantite+1) * valeur <= budget:
    #             quantite+=1
    #         if quantite > 0:
    #             Achats_possibles[cle] = {"Prix unitaire": valeur, "Quantité": quantite}
    # return Achats_possibles

print(Pouvoir_Achat(magasin, budget))