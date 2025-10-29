import socket
import threading
import socketserver
from pathlib import Path
import os
import sys
import binascii
from datetime import datetime


# global HOST
global PORT


class MyUDPHandler(socketserver.BaseRequestHandler):
    def handle(self):
        print("Respuesta del servidor")
        data = self.request[0].strip()
        socket = self.request[1]
        
        binary_field = bytearray(data)
        print("Valor recibido (string): ", binary_field.decode("utf-8"))
        try:
            with open('./logs.txt','a') as file:
                file.write("Probando\n")
                file.write(f"Valor recibido (string): {binary_field.decode('utf-8')}\n")
        except:
            print("Error al escribir en el archivo de log")

if __name__ == "__main__":
    HOST, PORT = "localhost", 9999
    with socketserver.UDPServer((HOST, PORT), MyUDPHandler) as server:
        server.serve_forever()
