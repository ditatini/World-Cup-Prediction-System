import openpyxl
from openpyxl import Workbook

def exportar_datos():
    #Escritura en archivo excel (Exporto mis datos)
    mi_libro = Workbook() #creo un libro de excel
    hoja = mi_libro.active #selecciono hoja activa
    hoja.title = "Clientes" #Le cambio el nombre a la hoja activa

    #Agrego elementos a mi archivo excel
    hoja.append(["Cédula", "Nombre", "Apellido"])
    hoja.append(["1234", "Juan", "Pérez"])
    mi_libro.save("Clientes.xlsx")


def importar_datos():
    el_libro = openpyxl.load_workbook("Clientes.xlsx")
    hoja_clientes = el_libro["Clientes"]

    for fila in hoja_clientes.rows:
        print(fila[0].value, fila[1].value, fila[2].value)


importar_datos()

