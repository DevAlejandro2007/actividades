#Diccionario:

usuarios = {}
usuarios_referidos = {}

#Funciones:

def mostrar_menu():
    print("="*50+"\n")
    print("MENÚ DE REGISTRO DE USUARIOS\n")
    print("="*50+"\n")
    print("1. Registrar un nuevo usuario\n")
    print("2. Registrar un usuario referido a tu nombre\n")
    print("3. Ver estadisticas generales\n")
    print("4. Ver usuarios registrados (SOLO ADMIN)\n") #Contraseña: adminufc325
    print("5. Salir\n")
    print("="*50)

def sin_enies(cadena):
    enies = "ñÑ"
    sin_enies = "nN"
    for i in range(len(enies)):
        cadena = cadena.replace(enies[i], sin_enies[i])
    return cadena

def sin_tildes(cuerda):
    tildes = "áéíóú"
    reemplazo = "aeiou"
    for i in range(len(tildes)):
        cuerda = cuerda.replace(tildes[i], reemplazo[i])
    return cuerda

def seguro_nombre(usuario):
    seguro = sin_tildes(input(f"¿Estás seguro de que tu nombre es '{usuario}'? (si/no): ")).lower()
    if seguro == "no":
        repeat = True
        while repeat:
            usuario = sin_enies(sin_tildes(input("¿Cuál es tu nombre completo?: ")))
            seguro = sin_tildes(input(f"¿Estás seguro de que tu nombre es '{usuario}'? (si/no): ")).lower()
            if seguro == "si":
                repeat = False
    return usuario

def seguro_nombre_referido(nombre_referido):
    seguro = sin_tildes(input(f"¿Estás seguro de que {nombre_referido} es el nombre de la persona que deseas registrar? (si/no): ")).lower()
    if seguro == "no":
        repeat = True
        while repeat:
            nombre_referido = sin_enies(sin_tildes(input("¿Cuál es el nombre de la persona que deseas registrar?: ")))
            seguro = sin_tildes(input(f"¿Estás seguro de que {nombre_referido} es el nombre de la persona que deseas registrar? (si/no): ")).lower()
            if seguro == "si":
                repeat = False
    return nombre_referido
        
def parametro_edad(edad, es_referido=False):
    repeat = True
    while repeat:
        if edad < 0 or edad > 120:
            print("La edad no puede ser negativa, ni poco probable. Inténtalo de nuevo.")
            if es_referido:
                edad = int(input("¿Cuál es la edad de la persona que deseas registrar?: "))
            else:
                edad = int(input("¿Cuál es tu edad?: "))
        else:
            if es_referido:
                seguro = sin_tildes(input(f"¿Estás seguro de que {edad} es la edad del usuario que deseas registrar? (si/no): ")).lower()
            else:
                seguro = sin_tildes(input(f"¿Estás seguro de que {edad} es tu edad? (si/no): ")).lower()                
        if seguro == "si":
            repeat = False
        elif seguro == "no":
            if es_referido:
                edad = int(input("¿Cuál es la edad de la persona que deseas registrar?: "))
            else:
                edad = int(input("¿Cuál es tu edad?: "))
    return edad
            
def registrar_usuario():
    opcion = sin_tildes(input("¿Deseas registrarte como usuario? (si/no): ")).lower()
    if opcion == "no":
        print("Volviendo al menú principal...")
        return
    elif opcion == "si":
        nombre = sin_enies(sin_tildes(input("¿Cuál es tu nombre completo?: "))).title()
        nombre = seguro_nombre(nombre)
        edad = int(input("¿Cuál es tu edad?: "))
        edad = parametro_edad(edad, es_referido=False)
        ciudad = sin_enies(sin_tildes(input("¿En qué ciudad resides?: "))).capitalize()
        import datetime
        hoy = datetime.date.today()
        print(f"Registro realizado el {hoy.day}/{hoy.month}/{hoy.year}")
        usuarios = {"nombre": nombre,
                    "edad": edad,
                    "ciudad": ciudad,
                    "fecha": f"{hoy.day}/{hoy.month}/{hoy.year}"}
        return usuarios

def guardar_usuario(usuarios):
    with open("usuarios4.txt", "a") as archivo:
        archivo.write("="*50+"\n")
        archivo.write("|(USUARIO REGISTRADO)|\n")
        archivo.write("="*50+"\n")
        archivo.write(f"Usuario: {usuarios['nombre']}\n")
        archivo.write(f"Edad: {usuarios['edad']}\n")
        archivo.write(f"Ciudad:  {usuarios['ciudad']}\n")
        archivo.write(f"Fecha de registro: {usuarios['fecha']}\n")
        if usuarios['edad'] >= 18:
            archivo.write("Usuario mayor de edad\n")
        else:
            archivo.write("Usuario menor de edad\n")
        archivo.write("-"*50+"\n")
        print("¡Usuario exitosamente guardado en nuestro sistema!")

def registrar_referido():
    opcion = sin_tildes(input("¿Deseas registrar a un usuario a tu nombre? (si/no): ")).lower()
    if opcion == "no":
        print("Volviendo al menú principal.")
        return
    elif opcion == "si":
        nombre_registrador = sin_enies(sin_tildes(input("¿Cuál es tu nombre completo?: "))).title()
        nombre_registrador = seguro_nombre(nombre_registrador)
        nombre_referido = sin_enies(sin_tildes(input("¿Cuál es el nombre de la persona que deseas registrar?: "))).title()
        nombre_referido = seguro_nombre_referido(nombre_referido)
        edad_referido = int(input("¿Cuál es la edad de la persona que deseas registrar?: "))
        edad_referido = parametro_edad(edad_referido, es_referido=True)
        ciudad_referido = sin_enies(sin_tildes(input("¿En qué ciudad reside el usuario a registrar?: "))).capitalize()
        import datetime
        hoy = datetime.date.today()
        print(f"Registro realizado el {hoy.day}/{hoy.month}/{hoy.year}")
        usuarios_referidos = {"nombre_registrador": nombre_registrador,
                    "nombre_referido": nombre_referido,
                    "edad": edad_referido,
                    "ciudad": ciudad_referido,
                    "fecha": f"{hoy.day}/{hoy.month}/{hoy.year}"}
        return usuarios_referidos
    
def guardar_referido(usuarios_referidos):
    with open("usuarios4.txt", "a") as archivo:
        archivo.write("="*50+"\n")
        archivo.write("|||USUARIO REGISTRADO POR OTRO USUARIO|||\n")
        archivo.write("="*50+"\n")
        archivo.write(f"Usuario por el que fue registrado: {usuarios_referidos['nombre_registrador']}\n")
        archivo.write(f"Usuario: {usuarios_referidos['nombre_referido']}\n")
        archivo.write(f"Edad: {usuarios_referidos['edad']}\n")
        archivo.write(f"Ciudad: {usuarios_referidos['ciudad']}\n")
        archivo.write(f"Fecha del registro: {usuarios_referidos['fecha']}\n")
        if usuarios_referidos['edad'] >= 18:
            archivo.write("Usuario mayor de edad\n")
        else:
            archivo.write("Usuario menor de edad\n")
        archivo.write("="*50+"\n")
    print("¡Usuario exitosamente guardado a tu nombre en nuestro sistema!")

def estadisticas():
    edad_usuarios = cargar_edades_desde_archivo()
    print("+-"*25+"\n")
    print("ESTADÍSTICAS GENERALES\n")
    print("+-"*25+"\n")
    import statistics
    if len(edad_usuarios) == 0:
            print("Todavía no hay suficientes datos como para generar estadisticas, intentalo más tarde:")
            return
    promedio = statistics.mean(edad_usuarios)
    mediana = statistics.median(edad_usuarios)
    minima = min(edad_usuarios)
    maxima = max(edad_usuarios)
    varianza = statistics.variance(edad_usuarios)
    print(f"Promedio: {promedio}")
    print(f"Mediana: {mediana}")
    print(f"Mínimo: {minima}")
    print(f"Máximo: {maxima}")
    print(f"Varianza: {varianza}")

def ver_usuarios():
    contraseña = input("Ingresa la contraseña de administrador:")
    if contraseña == "adminufc325":
        try:
            with open("usuarios4.txt", "r") as archivo:
                contenido = archivo.read()
                if contenido.strip() == "":
                    print("El archivo está vacío. Volviendo al menú principal...")
                else:
                    print(contenido)
        except FileNotFoundError:
            print("No hay usuarios registrados aún. Volviendo al menú principal...")
    else:
        print("Contraseña incorrecta, volviendo al menú principal...")

def cargar_edades_desde_archivo():
    edad_usuarios = []
    try:
        with open("usuarios4.txt", "r") as archivo:
            for linea in archivo:
                if linea.startswith("Edad:"):
                    edad = int(linea.split(":")[1].strip())
                    edad_usuarios.append(edad)
    except FileNotFoundError:
        pass
    return edad_usuarios

#Código en acción:

while True:
    mostrar_menu()
    try:
        opcion = int(input("¿Qué deseas hacer? (1-5): "))
    except ValueError:
        print("Ingresa un número válido.")
        continue
    if opcion == 1:
        usuario = registrar_usuario()
        if usuario is not None:
            guardar_usuario(usuario)
    elif opcion == 2:
        usuarios_referidos = registrar_referido()
        if usuarios_referidos is not None:
            guardar_referido(usuarios_referidos)
    elif opcion == 3:
        estadisticas()
    elif opcion == 4:
        ver_usuarios()
    elif opcion == 5:
        print("¡Gracias por usar el programa!. Saliendo...")
        break
