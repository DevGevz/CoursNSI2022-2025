magasin = {"Sabre laser" : 229.0, "Etoile ninja" : 29.95, "Cape" : 75.0, "Baguette" : 35.0,
 "Chapeau" : 12.0, "Bandeau" : 12.0, "Balai" : 130.0}

panier1 = {"Sabre laser" : 2, "Balai" : 3, "Chapeau" : 1}

def total(s, p):
    sum =0
    for i in p.keys():
        for j in s.keys():
          if i==j:
              sum+= s[i]*p[i]
    return sum

print(total(magasin, panier1))


wallet = 30
def PouvoirAchat(s, w):
    choices={}
    for i in s.keys():
        if w >= s[i]:
            choices[i]= s[i]
    return choices

print(PouvoirAchat(magasin, wallet))


def lettresACouper(mot):
    lettres= ['a', 'e', 'i', 'o', 'u', 'y']
    motF=''
    for i in mot:
        for lettre in lettres:
            if i ==lettre:
                motF+=i     
    return motF

print(lettresACouper("Chaleta"))


def RechercheDPR(l, x):
    if len(l)<=1:
        return l[0]==x
    else:
        if x>= l[len(l)//2]:
            return RechercheDPR(l[len(l)//2:], x)
        else:
            return RechercheDPR(l[:len(l)//2], x)

print("-->",RechercheDPR([1,2,3,4,5], 5))


def puissanceDPR(x, n):
    if n < 1:
        return 1
    else:
        if n%2 ==0:
            return puissanceDPR(x*x, n//2)
        else:
            return x* puissanceDPR(x*x, n//2)
        
print("2 puissance 4=", puissanceDPR(2, 4))