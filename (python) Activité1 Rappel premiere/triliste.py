Notes = [12,13,5,1,8,15,17,2,16]
n=len(Notes)-1

def selec(Notes):
    for i in range(0,n):
        mini= Notes[i]
        pmin = i
        for j in range(i+1,n):
            if Notes[j]<mini:
                mini= Notes[j]
                pmin= j
        Notes[pmin] =Notes[i]
        Notes[i] = mini
    return Notes
print(selec(Notes))