def mult(a, b):
    res = 0
    if a < 0:#si a est negatif
        aux1 = -a
        if b <0:#tester si b est aussi négatif
            for i in range(0, -b):
                res+=a
        else:#si b est positif et a negatif
            for i in range(0, b):
                res+=a       
                
    elif a>0:#si a est positif
        aux1 =a
        if b < 0:#si b est negatif
            aux2 = -b
            for i in range(0,a):
                res+=b
        else:#si b est positif aussi
            aux2 = b
            for i in range(0, a):
                res+=b
    return res




def multv2(a, b):
    res =0
    if a < 0 and b<0:
        a = -a
        b =-b
        for i in range(0, a):
            res+=b
    elif a <0 and b>0:
        for i in range(0, b):
            res +=a
    elif a>0 and b<0:
        for i in range(0, a):
            res+=b
    else:
        for i in range(0,a):
            res+=b
            
    return res

def multv3(a, b):
    