import flet as ft
from vista import Pantalla
from observador import ConcreteObserverA

if __name__ == "__main__":
    pantalla = Pantalla()
    observador_a = ConcreteObserverA(pantalla)
    pantalla.notificar('Estado inicial - Iniciando Pantalla')
    ft.app(target=pantalla.main)   