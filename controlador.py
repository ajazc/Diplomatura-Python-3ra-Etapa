###clase controlador que maneja regex en los input de la vista
import re
import datetime

class Controlador:
    
    @staticmethod
    def validar_descripcion(descripcion):
        # Validar que la descripcion no este vacia y no tenga caracteres especiales
        if not descripcion or re.search(r'[^a-zA-Z0-9\s]', descripcion):
            return False
        return True
    @staticmethod
    def validar_fecha(fecha):
        # Validar que la fecha tenga el formato correcto (DD/MM/AAAA)
        try:
            datetime.datetime.strptime(fecha, '%d/%m/%Y')
            return True
        except ValueError:
            return False
    @staticmethod
    def validar_monto(monto):
        # Validar que el monto sea un numero positivo
        try:
            if float(monto) < 0:
                return False
            return True
        except ValueError:
            return False
    @staticmethod
    def validar_busqueda(palabra):
        # Validar que la palabra de busqueda no tenga caracteres especiales
        if not palabra or re.search(r'[^a-zA-Z0-9\s]', palabra):
            return True
        return False
    