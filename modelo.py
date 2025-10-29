import sqlite3
from sqlite3 import Error
import datetime
import sys 
import binascii
import socket

class BaseDatos:
    def __init__(self, nombre_tabla):
        #Constructor para cuando inicialice la clase se conecte y cree la tabla si no existe
        try: 
            con = self.conexion()
            
            cursor = con.cursor()
            
            sql = "CREATE TABLE IF NOT EXISTS " + nombre_tabla + " (id integer PRIMARY KEY, descripcion VARCHAR(100) NOT NULL, fecha DATE, monto integer )"
            
            cursor.execute(sql)
            
            con.commit()
            
            #CREAR UN ARCHIVO DE LOG 
            #with open('logs.txt','w+') as file:
            #    DiaHora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            #    file.write(DiaHora + ' Se conecto a la base de datos: ' + nombre_tabla + '\n')
                
            
        except:
            print('ERROR: No se pudo crear la tabla')
            
    def conexion(self):
        try:
            con = sqlite3.connect('db-gastos.db')
        except:
            print('ERROR: No se pudo conectar a la base de datos')                    
        return con
    ##Aca iran los metodos que son necesarios para administrar la base de datos
    ##Agregar decoradores
    def decorador_insertar(funcion):
        def funcion_interna(self, descripcion, fecha, monto):
            funcion(self, descripcion, fecha, monto)
            HOST, PORT = "localhost", 9999
            data = " ".join(sys.argv[1:])
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            mensaje = "Mensaje desde Cliente en Decorador - Nuevo Elemento Guardado "+ descripcion+ " " + fecha + " " + str(monto)
            sock.sendto(mensaje.encode("UTF-8"), (HOST, PORT))
            
            
        return funcion_interna

    @decorador_insertar      
    def insertar_datos(self, descripcion, fecha, monto):
        try:
            #obtenr cursor del objeto conexion
            con = self.conexion()
            cursor = con.cursor()
            data = (descripcion, fecha, monto)
            #Script sql que inserte datos
            sql="INSERT INTO gastos(descripcion, fecha, monto) VALUES(?, ?, ?)"
            cursor.execute(sql, data)
            con.commit()
        except:
            print('Error: No se agrego el registro')
            
    def decorador_editar(funcion):
        def funcion_interna(self, id, descripcion, fecha, monto):
            funcion(self, id, descripcion, fecha, monto)
            HOST, PORT = "localhost", 9999
            data = " ".join(sys.argv[1:])
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            mensaje = "Mensaje desde Cliente en Decorador - Elemento Editado Correctamente "+ descripcion+ " " + fecha + " " + str(monto)
            sock.sendto(mensaje.encode("UTF-8"), (HOST, PORT))
            
        return funcion_interna

    @decorador_editar   
    def editar(self, id, descripcion, fecha, monto):
        try:
            con = self.conexion()
            cursor = con.cursor()
            data = (descripcion, fecha, monto, id)
            sql = "UPDATE gastos SET descripcion = ? , fecha = ?, monto = ? WHERE id = ?"
            cursor.execute(sql, data)
            con.commit()
        except: 
            print('Error: Al Editar el Registro')
            
    def decorador_eliminar(funcion):
        def funcion_interna(self, id):
            funcion(self, id)
            HOST, PORT = "localhost", 9999
            data = " ".join(sys.argv[1:])
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            mensaje = "Mensaje desde Cliente en Decorador - Elemento eliminado Correctamente "
            sock.sendto(mensaje.encode("UTF-8"), (HOST, PORT))
        return funcion_interna
    
    @decorador_eliminar
    def eliminar_gasto(self, id):
        try:            
            con = self.conexion()
            cursor = con.cursor()
            cursor.execute("DELETE FROM gastos WHERE id = ?", (id,))
            con.commit()
        except: 
            print('Error: Al Eliminar el Registro')
            
    def buscar(self, palabra):
        try:
            #Buscar un gasto por descripcion
            con = self.conexion()
            cursor = con.cursor()
            print(palabra)
            if palabra == "":
                sql = "SELECT * FROM gastos"    
            else:
                sql = f"SELECT * FROM gastos WHERE descripcion like '{palabra}%'"       
            cursor.execute(sql)
            rows = cursor.fetchall()
            return rows
        except:
            print('Error: Al Buscar el Registro')
            return []
        
    def seleccionar_todos(self):
        #todos los registros de la tabla gastos
        try:    
            con = self.conexion()
            cursor = con.cursor()
            sql = "SELECT * FROM gastos ORDER BY id DESC"
            cursor.execute(sql)
            rows = cursor.fetchall()
            return rows
        except:
            print('Error: Al Seleccionar los Registros')
            return []
            



