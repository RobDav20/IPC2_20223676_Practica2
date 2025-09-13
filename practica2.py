import time
from graphviz import Digraph

class Paciente:

    def __init__(self, nombre, edad, espe_medica):
        self.nombre = nombre
        self.edad = edad
        self.espe_medica = espe_medica
        self.puntero = None

class cola:
    def __init__(self):
        self.fila = None
        self.contador = 0

    def llegada(self, paciente):
        if self.fila is None:
            self.fila = paciente
        else:
            mover = self.fila
            while mover.puntero is not None:
                mover = mover.puntero
            mover.puntero = paciente

    def atencion(self): ## hay que hacer un llamamiento a cada uno, porque si solo lo llamo una vez, la primera persona se quita, pero las otras no, ese es el punto, quitar a todos y dejarlas vacia
        while self.fila:
            paciente = self.fila
            espe = self.fila.espe_medica
            name = self.fila.nombre
            edad = self.fila.edad##nombre del paciente quitado

            if espe == "medicina general":
                print(f'{name} esta siendo atendido')
                print(f'Dato')
                print(f'Edad: {edad}, Area de Atencion: {espe}')
                print(f'El paciente ha esperado {self.contador}')
                print("*"*5, "tiempo de atencion", "*"*5)
                cronometro = medicina_general()
                agregar = cronometro.tiempo
                cronometro.hora()
                print("El paciente ya ha sido atendido")
                self.contador += agregar

            if espe == "pediatria":
                print(f'{name} esta siendo atendido')
                print("*"*5,'Datos:', "*"*5)
                print(f'Edad: {edad}, Area de Atencion: {espe}')
                print(f'El paciente ha esperado {self.contador}')
                print("*" * 5, "tiempo de atencion", "*" * 5)
                cronometro = pediatria()
                agregar = cronometro.tiempo
                cronometro.hora()
                print("El paciente ya ha sido atendido")
                self.contador += agregar

            if espe == "ginecologia":
                print(f'{name} esta siendo atendido')
                print("*"*5,'Datos:', "*"*5)
                print(f'Edad: {edad}, Area de Atencion: {espe}')
                print(f'El paciente ha esperado un tiempo {self.contador}')
                print("*" * 5, "tiempo de atencion", "*" * 5)
                cronometro = ginecologia()
                agregar = cronometro.tiempo
                cronometro.hora()
                print("El paciente ya ha sido atendido")
                self.contador += agregar

            if espe == "dermatologia":
                print(f'{name} esta siendo atendido')
                print("*"*5,'Datos:', "*"*5)
                print(f'Edad: {edad}, Area de Atencion: {espe}')
                print(f'El paciente ha esperado {self.contador}')
                print("*" * 5, "tiempo de atencion", "*" * 5)
                cronometro = dermatologia()
                agregar = cronometro.tiempo
                cronometro.hora()
                print("El paciente ya ha sido atendido")
                self.contador += agregar

            self.fila = self.fila.puntero
        print("Ya no hay pacientes")

    def dibujar_cola(self):
        dot = Digraph(comment='Cola de Pacientes')
        dot.attr(rankdir='LR')  # Cola de izquierda a derecha

        colores = {
            "medicina general": "lightblue",
            "pediatria": "lightgreen",
            "ginecologia": "pink",
            "dermatologia": "orange"
        }

        actual = self.fila
        while actual:
            color = colores.get(actual.espe_medica, "white")
            dot.node(actual.nombre, f'{actual.nombre}\nEdad: {actual.edad}\n{actual.espe_medica}', style='filled', fillcolor=color)
            if actual.puntero:
                dot.edge(actual.nombre, actual.puntero.nombre)
            actual = actual.puntero

        dot.render('cola_pacientes', format='png', cleanup=True)
        print("Diagrama creado: cola_pacientes.png")

class medicina_general:

    def __init__(self):
        self.tiempo = 10

    def hora(self): ##600
        for x in range(self.tiempo, 0, -1):
            segundos = x % 60
            minutos = int(x / 60) % 60
            print(f'{minutos:02}:{segundos:02}')
            time.sleep(1)

class pediatria: ## 15 minutos

    def __init__(self):
        self.tiempo = 15

    def hora(self):  ##900
        for x in range(self.tiempo, 0, -1):
            segundos = x % 60
            minutos = int(x / 60) % 60
            print(f'{minutos:02}:{segundos:02}')
            time.sleep(1)

class ginecologia: ## 20 minutos

    def __init__(self):
        self.tiempo = 20

    def hora(self): ##1200
        for x in range(self.tiempo, 0, -1):
            segundos = x % 60
            minutos = int(x / 60) % 60
            print(f'{minutos:02}:{segundos:02}')
            time.sleep(1)

class dermatologia: ## 25 minutos

    def __init__(self):
        self.tiempo = 25

    def hora(self):    ##1500
        for x in range(self.tiempo, 0, -1):
            segundos = x % 60
            minutos = int(x / 60) % 60
            print(f'{minutos:02}:{segundos:02}')
            time.sleep(1)

cola = cola()
cola.llegada(Paciente("Roberto", "34", "ginecologia"))
cola.llegada(Paciente("Juan", "4", "ginecologia"))
cola.llegada(Paciente("Gabriel", "14", "medicina general"))
cola.llegada(Paciente("Ramirez", "20", "pediatria"))
cola.llegada(Paciente("Fabiola", "41", "ginecologia"))
cola.llegada(Paciente("Chancho", "21", "medicina general"))

cola.dibujar_cola()

cola.atencion()
cola.atencion()
cola.atencion()
cola.atencion()
cola.atencion()
cola.atencion()
cola.atencion()


