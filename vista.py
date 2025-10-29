import flet as ft
import datetime
from modelo import BaseDatos
from controlador import Controlador
from observador import Sujeto

### para el server
from pathlib import Path
import subprocess
import threading
import os
import sys
theproc=None
class Pantalla(Sujeto):
    def __init__(self):
        self.page = None
        self.db = None
        self.descripcion = None
        self.fecha_input = None
        self.monto = None
        self.bt_agregar_gasto = None
        self.busqueda = None
        self.bt_buscar_gasto = None
        self.bt_editar_gasto = None
        self.tabla_resultados = None
        self.t = None
        self.id_gasto = None
        self.fecha = None
        self.bt_servidor = None
        self.bt_servidor_apagar = None
        self.ruta_server = ''
       
    def main(self, page: ft.Page):
        
        self.page = page
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.scroll = ft.ScrollMode.ADAPTIVE
        ## INICIO LA BASE DE DATOS 
        self.db = BaseDatos("gastos") # Creo la conexion a la base de datos y la tabla
        self.tabla_resultados = ft.Column()
        page.title = "Aplicacion - Control Gastos - POO"
        
        ## MENSAJE NOTIFICACION DE ACCION 
        self.t = ft.Text(color=ft.Colors.PINK_600, size=18, weight=ft.FontWeight.BOLD, bgcolor=ft.Colors.YELLOW_100, text_align=ft.TextAlign.CENTER)  
        self.id_gasto = ft.Text()
        self.fecha = ft.ElevatedButton("Elige Fecha", icon=ft.Icons.CALENDAR_MONTH, on_click=lambda e: self.page.open(
                ft.DatePicker(
                            first_date=datetime.datetime( day=1, month=10, year=2000),
                            last_date=datetime.datetime(day=1, month=10, year=2030),
                            on_change=self.handle_change,
                            on_dismiss=self.handle_dismissal,
                        )
        ))
        
        self.descripcion = ft.TextField(label="Descripción del gasto") # descripcion
        self.fecha_input = ft.TextField(label="Fecha del Gasto") # fecha del gasto
        self.monto = ft.TextField(label="Importe")
        self.bt_agregar_gasto = ft.ElevatedButton(text="Agregar Gasto", on_click=self.guardar_gasto)
        self.busqueda = ft.TextField(label="Buscar Gasto", hint_text="Ingrese la descripcion del gasto") # descripcion
        self.bt_buscar_gasto = ft.ElevatedButton(text="Buscar Gasto", on_click=self.buscar_gasto)
        self.bt_editar_gasto = ft.ElevatedButton(text="Editar Gasto", on_click=self.editar_gasto)
        self.bt_servidor = ft.ElevatedButton(text="Encender Servidor", on_click=self.try_connection)
        self.bt_servidor_apagar = ft.ElevatedButton(text="Apagar Servidor", on_click=self.stop_server)
        self.tabla_resultados = ft.Column([ ft.Container(content=self.construir_tabla()) ])
        contenedor = self.construir_pantalla()
        self.page.add(contenedor)
        
        
        #CONFIGURAR SERVIDOR PARA LANZARLO
        #PASO 1 - AGREGO RUTA A SERVIDOR
        self.raiz = Path(__file__).resolve().parent
        self.ruta_server = os.path.join(self.raiz,  'Servidor', 'server.py')
        
    ####################################################
    def actualizar_tabla(self):
        self.tabla_resultados.controls.clear()
        self.tabla_resultados.controls.append(self.construir_tabla())
        self.page.update()
  
    def actualizar_tabla_busqueda(self, resultado_busqueda):
        columnas = [
                ft.DataColumn(label=ft.Text("ID")),
                ft.DataColumn(label=ft.Text("Descripcion")),
                ft.DataColumn(label=ft.Text("Monto")),
                ft.DataColumn(label=ft.Text("Fecha")),
                ft.DataColumn(label=ft.Text("Editar")),
                ft.DataColumn(label=ft.Text("Eliminar"))]
        filas = []
        for gastos in resultado_busqueda:
            fila = ft.DataRow(cells=[
            ft.DataCell(ft.Text(str(gastos[0]))),
            ft.DataCell(ft.Text(gastos[1])),
            ft.DataCell(ft.Text(gastos[2])),
            ft.DataCell(ft.Text(gastos[3])),
            ft.DataCell(ft.ElevatedButton(text="Editar", bgcolor=ft.Colors.YELLOW_400)),
            ft.DataCell(ft.ElevatedButton(text="Eliminar",  data=gastos[0], bgcolor=ft.Colors.RED_400, on_click=self.eliminar_gasto))])
            
            filas.append(fila)
        self.tabla_resultados.controls.clear()
        self.tabla_resultados.controls.append(ft.DataTable(bgcolor=ft.Colors.GREEN_700, columns=columnas, rows=filas))
        self.page.update()
    
    ##############################################################  
    #Funcion eliminar
    def eliminar_gasto(self, e):
        #print(e.control.data)
        id_eliminar = int(e.control.data)
        self.db.eliminar_gasto(id_eliminar)
        self.t.value = f"Se elimino el gasto con el ID: '{id_eliminar}'"
        self.actualizar_tabla()
    #############################################################
    
    #############################################################
    #Esto seria parte de la carga"  
    def guardar_gasto(self,e):
            self.t.value = f"Los valores a guardar en la base de datos son:\n Descripcion del Gasto: {self.descripcion.value} \n Fecha del Gasto: {self.fecha_input.value} \n Importe: {self.monto.value}"
            #aca utilizo la clase Controlador para validar los datos ingresados
            if Controlador.validar_descripcion(self.descripcion.value) and Controlador.validar_fecha(self.fecha_input.value) and Controlador.validar_monto(self.monto.value):                
            #if self.descripcion.value == "" or self.fecha_input.value == "" or self.monto.value == "":                
                self.db.insertar_datos(self.descripcion.value, self.fecha_input.value, self.monto.value)
                self.actualizar_tabla()
            else:
                self.t.value = "Error: Debe completar todos los campos correctamente."
                self.page.update()
                return
            
    
    ############################
    #ESTA FUNCION ACTUA CUANDO CAMBIA EL VALOR DEL DATEPICKER
    def handle_change(self, e):
        self.page.add(ft.Text(f"Fecha Elegida: {e.control.value.strftime('%d/%m/%Y')}"))
        self.fecha_input.value = e.control.value.strftime('%d/%m/%Y')
        self.page.update()
    ############################
    #ESTA FUNCION ACTUA CUANDO SE LIMPIA LOS VALORES DEL DATEPICKER
    def handle_dismissal(self,e):
        self.page.update()
    ############################
           
    def editar_gasto(self, e):
        self.db.editar( self.id_gasto.value , self.descripcion.value, self.fecha_input.value, self.monto.value)
        self.t.value = f"Los valores a EDITAR en la base de datos son:\n Descripcion del Gasto: {self.descripcion.value} \n Fecha del Gasto: {self.fecha_input.value} \n Importe: {self.monto.value}"
        self.actualizar_tabla()
        
    
    #################################################
    #Esto seria la busqueda#
    def buscar_gasto(self,e):
        #if self.busqueda.value == "":
        if Controlador.validar_busqueda(self.busqueda.value):
            self.t.value = "Mostrando todos los gastos"
            self.page.update()
            return
        else:
            self.t.value = f"Buscando el gasto: '{self.busqueda.value}'"
            palabra = self.busqueda.value
            
            resultado_busqueda = self.db.buscar(palabra)
            self.actualizar_tabla_busqueda(resultado_busqueda)
            
    
    #################################################
    #funcion EDITAR 
    def editar(self, e):
        gasto_editar = e.control.data
        self.id_gasto.value = gasto_editar[0]
        self.descripcion.value = gasto_editar[1]
        self.fecha_input.value = gasto_editar[2]
        self.monto.value = gasto_editar[3]  
        self.page.update()
        
    ##################################################
    def construir_tabla(self):
        resultado_bd = self.db.seleccionar_todos()
        columnas = [
                ft.DataColumn(label=ft.Text("ID")),
                ft.DataColumn(label=ft.Text("Descripcion")),
                ft.DataColumn(label=ft.Text("Monto")),
                ft.DataColumn(label=ft.Text("Fecha")),
                ft.DataColumn(label=ft.Text("Editar")),
                ft.DataColumn(label=ft.Text("Eliminar"))
        ]
        filas = []
        for gastos in resultado_bd:
            fila = ft.DataRow(cells=[
                ft.DataCell(ft.Text(gastos[0])),
                ft.DataCell(ft.Text(gastos[1])),
                ft.DataCell(ft.Text(gastos[2])),
                ft.DataCell(ft.Text(gastos[3])),
                ft.DataCell(ft.ElevatedButton(text="Editar", data=gastos, bgcolor=ft.Colors.YELLOW_400, on_click=self.editar)),
                ft.DataCell(ft.ElevatedButton(text="Eliminar",  data=gastos[0], bgcolor=ft.Colors.RED_400, on_click=self.eliminar_gasto))
                
            ])
            filas.append(fila)
        return ft.DataTable(
            bgcolor=ft.Colors.GREEN_700,
                    columns=columnas,
                    rows=filas)
    
    def construir_pantalla(self):
        contenedor = ft.Container(
                    content=ft.Column([
                            self.t,
                            self.bt_servidor,
                            self.bt_servidor_apagar,
                            self.descripcion,
                            self.fecha,
                            self.fecha_input,
                            self.monto,                  
                            self.bt_agregar_gasto,
                            self.bt_editar_gasto,
                            self.busqueda,
                            self.bt_buscar_gasto,
                            self.tabla_resultados,
                            
                            ]),              
                    padding=20,
                    margin=10,
                    alignment=ft.alignment.center
            )
        return contenedor
    
    def try_connection(self, e =None): 
        global theproc
        if theproc is not None:
            try:
                theproc.kill()
            except Exception as e:
                print(f"Error al detener el servidor: {e}")
        threading.Thread(target=self.lanzar_servidor, args=(True,), daemon=True).start()
        self.notificar("Servidor iniciado en " + self.ruta_server)
        self.t.value = f"Servidor iniciado "
        self.actualizar_tabla()
    def lanzar_servidor(self, var):

        the_path =  self.ruta_server
        if var==True:
            global theproc
            theproc = subprocess.Popen([sys.executable, the_path])
            
            theproc.communicate()
            
        else:
            print("Error: No se pudo iniciar el servidor.")
        self.actualizar_tabla()
    # =================== INNIT AND STOP SERVER ====================== 
    def stop_server(self, e=None):

        global theproc
        if theproc is not None:
            try:
                theproc.kill()
                self.notificar("Servidor detenido en " + self.ruta_server)
                self.t.value = f"Servidor detenido"
            except Exception as e:
                print(f"Error al detener el servidor: {e}")
                
            theproc = None

#pantalla = Pantalla()
#ft.app(target=pantalla.main)