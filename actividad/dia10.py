#FUNCIONES DE APOYO:
def sin_enies(cuerda):
        enies = "ñÑ"
        sinenies = "nN"
        for i in range(len(enies)):
            cuerda = cuerda.replace(enies[i], sinenies[i])
        return cuerda

def sin_tildes(cuerda):
        tildes = "áéíóúÁÉÍÓÚ"
        sintildes = "aeiouAEIOU"
        for i in range(len(tildes)):
            cuerda = cuerda.replace(tildes[i], sintildes[i])
        return cuerda

#USUARIO:
class Usuario:
    def __init__(self, nombre, rol, edad, ciudad):
        self.nombre = nombre
        self.rol == rol
        self.edad = edad
        if self.edad >= 18:
            self.clasificacion_edad = "Mayor de edad"
        else:
            self.clasificacion_edad = "Menor de edad"
        self.ciudad = ciudad

    def nombre_seguro(self):
        repeat = True
        while repeat:
            seguro = sin_enies(sin_tildes(input(f"¿El nombre de usuario con el que te vas a registrar es '{self.nombre}'? (si/no): "))).lower()
            if seguro == "si":
                repeat = False
                return
            elif seguro == "no":
                self.nombre = sin_enies(sin_tildes(input(f"¿Cuál es tu nombre?: "))).title()
            else:
                print("Por favor selecciona una opción valida...")

    def rol_asignado(self):
        repeat = True
        while repeat:
            self.rol = sin_enies(sin_tildes(input("¿Vas a registrarte como usuario regular o como |admin|? (para registrarse como usuario admin se solicitará una contraseña) (regular/admin): "))).lower() #contraseña: adminpoo
            if self.rol == "regular":
                repeat = False
                self.rol = "regular"
                print(f"Rol asignado {self.rol}")
                return
            elif self.rol == "admin":
                contraseña = sin_enies(sin_tildes(input("¿Cuál es la contraseña de |admin|?: ")))
                if contraseña == "adminpoo":
                    repeat = False
                    self.rol = "admin"
                    print(f"Rol asignado {self.rol}")
                else:
                    print("Contraseña incorrecta. Si no la sabes, registrate como usuario regular.")
            else:
                print("Opción inválida. Debes elegir 'regular' o 'admin'.")


    def edad_validacion(self):
        repeat = True
        while repeat:
            if 0 <= self.edad <= 120:
                repeat = False
                return
            else:
                print("La edad no puede ser negativa o mayor a 120")    
                self.edad = int(input("¿Cuál es tu edad?: "))
    
    def edad_seguro(self):
        repeat = True
        while repeat:
            seguro = sin_tildes(input(f"¿Estás seguro de que '{self.edad}' es tu edad? (si/no): ")).lower()
            if seguro == "si":
                repeat = False
                return
            elif seguro =="no":
                self.edad = int(input("¿Cuál es tu edad?"))
                self.edad_validacion()
            else:
                print("Por favor selecciona una opción valida...")

    def es_mayor_de_edad(self):
        return self.edad >= 18

    def ciudad_seguro(self):
        repeat = True
        while repeat:
            seguro = sin_tildes(input(f"¿Estás seguro de que tu ciudad de residencia es '{self.ciudad}' (si/no): ")).lower()
            if seguro == "si":
                repeat = False
                return
            if seguro == "no":
                self.ciudad = sin_enies(sin_tildes(input("¿Cuál es tu ciudad de residencia?"))).capitalize()
            else:
                print("Por favor selecciona una opción valida...")

    def __str__(self):
        return f"Usuario: {self.nombre}, Rol: {self.rol}, Edad: {self.edad}, Clasificación: {self.clasificacion_edad}, Ciudad: {self.ciudad}"

#Sistema:
class SistemaUsuarios:
    def __init__(self):
        self.usuarios = []

    def registrar_usuario(self):
        nombre_usuario = sin_enies(sin_tildes(input("¿Cuál es tu nombre completo?")))
        



        