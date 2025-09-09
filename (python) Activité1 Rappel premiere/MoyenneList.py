Notes = [12,13,5,1,8,15,17,2,16]

def Moyenne(Notes):
    somme = 0
    n=0
    for i in Notes:
        somme+=i
        n+=1
    print("La moyenne des notes est:", somme/n)
Moyenne(Notes)