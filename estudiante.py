class Estudiante:

    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        print("Hola, mi nombre es", self.nombre)
        print("Tengo", self.edad, "años")
        print("Estudio", self.carrera)

    def estudiar(self):
        print(self.nombre, "está estudiando Programación Orientada a Objetos.")


estudiante1 = Estudiante("Angel", 20, "Tecnologías de la Información")
estudiante2 = Estudiante("Carlos", 21, "Ingeniería en Sistemas")


print("===== PRIMER ESTUDIANTE =====")
estudiante1.presentarse()
estudiante1.estudiar()

print("\n===== SEGUNDO ESTUDIANTE =====")
estudiante2.presentarse()
estudiante2.estudiar()
