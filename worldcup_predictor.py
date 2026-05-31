
from os import system,sys,path
import pickle
system("cls")
from datetime import date
from Obligatorio_2do_semestre import Controladora 
cont = Controladora()


#Menú
def mostrar_menu():
    print("Menú")
    print()
    print("1-Registrar Usuario")
    print("2-Ingresar Pronóstico")
    print("3-Ingresar Resultado del Partido")
    print("4-Listado de Partidos Pendientes")
    print("5-Tabla de Posiciones de la Penca")

    print("0-Salir")

def solicitar_opcion():
    opcion = int(input("Ingrese una opción: "))
    while opcion not in [0,1,2,3,4,5,6]:
        print("La opción ingresada no es válida")
        opcion = int(input("Ingrese una opción: "))

    return opcion

#Programa
def solicitar_fecha(titulo):
    print(titulo)
    anio = int(input("Ingrese el año: "))
    mes = int(input("Ingrese el mes: "))
    dia =  int(input("Ingrese el día: "))

    fecha = date(anio,mes,dia)
    return fecha

def registrar_usuario():
    cedula = input("Ingrese su número de cédula: ")
    usu = cont.buscar_usuario(cedula)

    if usu != None:
        print("El usuario de cédula", cedula, "ya fue registrado")
    else:
        nom = input("Ingrese su nombre: ")
        ape = input("Ingrese su apellido: ")
        fecha_nac = solicitar_fecha("- Fecha de nacimiento -")
        
        registro_ok = cont.registrar_usuario(cedula, nom, ape, fecha_nac)

        if registro_ok == True:
            print("¡El registro se realizó correctamente!") 

def pronostico():
    ced = input("Ingrese su cédula: ")
    usu = cont.buscar_usuario(ced)

    if usu != None:
        for partido in cont.lista_partidos:
            print(partido.codigo,partido.seleccion.pais,partido.seleccion2.pais)

        par=str.upper(input("Ingrese el código del partido: "))
        cod=cont.buscar_partido(par)
        if cod != None:
            gol1=int(input("Ingrese los goles que convertirá el equipo local: "))
            gol2=int(input("Ingrese los goles que convertirá el equipo visitante: "))

            registro_ok = cont.pronostico(par,gol1,gol2,usu)

            if registro_ok == True:
                print("Tu pronóstico fue ingresado correctamente")
                
        else:
            print("El código que ingresó no es válido")

    else:
        print("El usuario ingresado no existe")

        
def partido():
    for partido in cont.lista_partidos:
        print(partido.codigo,partido.seleccion.pais,partido.seleccion2.pais)
    cod = str.upper(input("Ingrese el codigo del partido: "))
    partido = cont.buscar_partido(cod)    
    if partido != None:
        if partido.estado_partido == "Pendiente":
            goles_1 = int(input("ingrese el resultado del local: "))
            goles_2 = int(input("ingrese el resultado del visitante: "))
            registro_ok = cont.partido(cod,goles_1,goles_2) 
            if registro_ok == True:
                print("El partido se ingreso correctamente ")

def lista_partidos_pendientes():
    
    for partido in cont.obtener_partidos():
        if partido.estado_partido!= "Finalizado":
            print("En el dia",partido.fecha_m,"a la hora",partido.hora_m, "se disputará el encuentro entre", partido.seleccion.pais,"vs",partido.seleccion2.pais)

def posiciones_penca():
    for tabla in cont.posiciones_penca():
        print(tabla.nombre,tabla.apellido,":", tabla.puntos)
    

def usuario():
    for usuario in cont.lista_usuarios:
        print(usuario.nombre,usuario.puntos)
 
def guardar_datos():
    try:
        ruta_ejecucion = sys.path[0]
        nombre_archivo = "datos.bin"
        ruta_completa = path.join(ruta_ejecucion,nombre_archivo)
        stream = open(ruta_completa,"wb")
        pickle.dump(cont,stream)
    except:
        print("Hubo un error, noi se pudo guardar")
    finally:
        stream.close()

def cargar_datos():
    global cont
    ruta_ejecucion = sys.path[0]
    nombre_archivo = "datos.bin"
    ruta_completa = path.join(ruta_ejecucion,nombre_archivo)
    if path.isfile(ruta_completa):
        stream = open(ruta_completa,"rb")
        cont = pickle.load(stream)
        stream.close()

cargar_datos()

#Funcionamiento del Menú
mostrar_menu()

opcion = solicitar_opcion()

while opcion != 0:
    if opcion == 1:
        registrar_usuario()
    if opcion == 2:
        pronostico()
    if opcion == 3:
        partido()
    if opcion == 4:
        lista_partidos_pendientes()
    if opcion == 5:
        posiciones_penca()
    if opcion == 6:
        usuario()
    
    input("Presione enter para continuar...")
    system("cls")
    mostrar_menu()
    opcion = solicitar_opcion()
    guardar_datos()

print("¡Hasta luego!", "\n",
        "Te esperamos pronto")
