magasin = {"Sabre laser" : 229.0, "Etoile ninja" : 29.95, "Cape" : 75.0, "Baguette" : 35.0,
 "Chapeau" : 12.0, "Bandeau" : 12.0, "Balai" : 130.0}

panier1 = {"Sabre laser" : 2, "Balai" : 3, "Chapeau" : 1}

def TotalDu(Shop, Cart):
    sum = 0
    for i in Shop.keys():
        for j in Cart.keys():
            if i == j:
                du = Shop[i]*Cart[j]
                sum+=du
    print(sum)

print(TotalDu(magasin, panier1))