import random 

organizacion = {}

def casillas():
    x = random.randint(1, 11)
    if x <= 1:
        return 2
    print(x)
    return x



def numero_aleatorio():
    return random.randint(1,100)

def organizar_numeros_menor_mayor(numeros):
    for j in range(len(numeros)):
        for i in range(len(numeros)):
            x1 = numeros[i]
            x2 = numeros[j]

            if x1 > x2:
                numeros[i] = x2
                numeros[j] = x1
            else:
                pass
        
        
    
    for i in numeros:
        print(i,":",numeros[i])


#for (i) in range(casillas()):
 #   organizacion[i] = numero_aleatorio()

for i in range(casillas()):
    organizacion[i] = numero_aleatorio()

for i in organizacion:
    print(i,":",organizacion[i])

print(len(organizacion))
input("siguiente")

organizar_numeros_menor_mayor(organizacion)


    