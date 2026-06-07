# estudiante.py

class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_datos(self):
        print("===== DATOS DEL ESTUDIANTE =====")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Carrera: {self.carrera}")

    def estudiar(self):
        print(f"{self.nombre} está estudiando la carrera de {self.carrera}.")

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} ha cumplido años. Ahora tiene {self.edad} años.")


# Creación de objetos
estudiante1 = Estudiante("Edison Santiago Pulamarin", 20, "Tecnologías de la Información")
estudiante2 = Estudiante("María López", 19, "Ingeniería Civil")

# Uso de métodos
estudiante1.mostrar_datos()
estudiante1.estudiar()
estudiante1.cumplir_anios()

print("\n")

estudiante2.mostrar_datos()
estudiante2.estudiar()
