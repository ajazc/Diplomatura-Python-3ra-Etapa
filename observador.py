import datetime
class Sujeto:

    observadores = []

    def agregar(self, obj):
        self.observadores.append(obj)

    def quitar(self, obj):
        pass

    def notificar(self, *args):
        for observador in self.observadores:
            observador.update(*args)


class Observador:
    def update(self):
        raise NotImplementedError("Delegación de actualización")


class ConcreteObserverA(Observador):
    def __init__(self, obj):
        self.observado_a = obj ## Pantalla es obj y pantalla hereda de Sujeto
        self.observado_a.agregar(self) ## Como hereda de sujeto entonces tiene la propiedad agregar 

    def update(self, *args):
        try:
             with open('logs.txt','a') as file:
                DiaHora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(DiaHora + ' Se inicio la pantalla de la app: \n')
        except Exception as e:
            print("Error al escribir en el archivo de log:", e)
        
        print("Actualización dentro de ObservadorConcretoA")
        print("Aquí están los parámetros: ", args)
