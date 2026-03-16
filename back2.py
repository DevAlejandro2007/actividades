numeros = [5, 1, 7, 3, 9, 2]

def mayores(numeros):

    mayor = numeros[0]

    for j in numeros:
        if j > mayor:
            mayor = j

    segundo_mayor = numeros[0]

    for k in numeros:
        if k > segundo_mayor and k < mayor:
            segundo_mayor = k

    print("Mayor:", mayor)
    print("Segundo mayor:", segundo_mayor)

mayores(numeros)

#----------------------------------------------------

numeros = [5, 1, 7, 3, 9, 2]

mayor = float("-inf")   
segundo = float("-inf")

for n in numeros:

    if n > mayor:
        segundo = mayor
        mayor = n

    elif n > segundo:
        segundo = n

print(mayor, segundo)