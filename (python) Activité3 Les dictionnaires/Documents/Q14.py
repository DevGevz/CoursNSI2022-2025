magasin = {"Sabre laser" : 229.0, "Etoile ninja" : 29.95, "Cape" : 75.0, "Baguette" : 35.0,
 "Chapeau" : 12.0, "Bandeau" : 12.0, "Balai" : 130.0}

budget = 30

def Pouvoir_Achat(Shop, budget):
    somme = {}
    for i,j in Shop.items():
        print(i)
        if j < budget:
            print("-->",i)
            somme[i]= j
            # somme+=i
    return somme
print(Pouvoir_Achat(magasin, budget))