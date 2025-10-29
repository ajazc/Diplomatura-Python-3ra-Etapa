import flet as ft
from vista import Pantalla
from observador import ConcreteObserverA
from Servidor import server
from pathlib import Path
import socketserver

#IMPORTANTE LEER: CONCEPTOS APLICADOS PARA LA ENTREGA

### EL PROYECTO INTEGRA DECORADORES PARA EL MODELO EN LAS OPERACIONES DE INSERTAR, ELIMINAR Y EDITAR

### DEJANDO UN REGISTRO EN UN ARCHIVO LOGS.TXT

### TAMBIEN INTEGRA EL PATRON OBSERVADOR QUE NOTIFICA CUANDO LA PANTALLA DE LA APP ES LANZADA EN LA CONSOLA Y LO REGISTRA EN EL LOG

### DICHOS DECORADORES SON CLIENTES QUE SE COMUNICAN CON EL SERVIDOR UDP

### EL SERVIDOR UDP REGISTRA EN UN ARCHIVO LOGS.TXT

### CADA ACCION REALIZADA EN LA BASE DE DATOS

### IMPORTANTE EL SERVIDOR DEBE SER LANZADO MEDIANTE EL BOTON ENCENDER SERVIDOR

if __name__ == "__main__":
    pantalla = Pantalla()
    observador_a = ConcreteObserverA(pantalla)
    pantalla.notificar('Estado inicial - Iniciando Pantalla')


    ft.app(target=pantalla.main)
