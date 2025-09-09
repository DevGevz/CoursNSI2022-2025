# DEBUT

# Définir Multiplication(a, b):
#     result = 0
#     Si a <0 :
#         Si b < 0:
#             Pour chaque tour i allant de 0 à b:
#                 result+= a
#         sinon:
#             Pour chaque tour i allant de 0 à b:
#                 result += -a
#     Si b <0:
#         Si a<0:
#             Pour chaque tour i allant de 0 à a:
#                 result+=b
#         sinon:
#             pour chaque tour i allant de 0 à a:
#                 result +=-b
#     sinon:
#         pour chaque tour i allant de 0 à b:
#             result+=a
# FIN

def mult(a,b):
    res = 0
    if a<0:
        if b<0:
            for i in range(0, b):
                res+=a
                
        else:
            for i in range(0, b):
                res+= -a
                
    elif b<0:
        if a<0:
            for i in range(0, a):
                res +=b
                
        else:
            for i in range(0, a):
                res+= -b
                
    else:
        for i in range(0, b):
            res+=a
    return res

print(mult(6, 7))    # 42
print(mult(-6, 7))   # -42
print(mult(6, -7))   # -42
print(mult(-6, -7))  # 42