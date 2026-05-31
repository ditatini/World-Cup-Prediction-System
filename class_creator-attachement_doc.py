from ast import Break
from datetime import date, time
from os import system
system ("cls")

# Definir clases
class Usuario():
    #Definir el constructor
    def __init__(self,ced,nom,ape,fecha_nac):
        self.cedula=ced
        self.nombre=nom
        self.apellido=ape
        self.fecha_nacimiento=fecha_nac
        self.puntos = 0

class Pronostico():
    #Definir el constructor
    def __init__(self,part,gol1,gol2,usu):
        self.partido= part
        self.goles1=gol1
        self.goles2=gol2
        self.usuario = usu

class Partido():
    #Definir el constructor
    def __init__(self,cod,fechm,horm,est_par,selecc,selecc2,goles_1,goles_2):
        self.codigo=cod
        self.fecha_m=fechm
        self.hora_m=horm
        self.estado_partido=est_par
        self.seleccion=selecc
        self.seleccion2=selecc2
        self.goles_visitante= goles_2
        self.goles_local= goles_1
    
        
    
class Seleccion():
    #Definir el constructor
    def __init__(self,country,nom_cap):
        self.pais=country
        self.nombre_capitan=nom_cap

class Controladora():
    def __init__ (self):
        self.lista_usuarios=[
        Usuario("24356873", "Edgar", "López", date(1989,5,10)),
        Usuario("54595142","Mateo","Ferreira",date(2004,4,30))]
        

        self.lista_selecciones=[Seleccion("Qatar","Hassan Al-Haidos"), Seleccion("Senegal","Kalidou Koulibaly"),
        Seleccion("Ecuador","Enner Valencia"), Seleccion("Paises Bajos","Virgil Van Dijk"), Seleccion("Inglaterra","Harry Kane"), Seleccion("Iran","Ehsan Hajsafi"), Seleccion("Estados Unidos","Tayler Adams"),
        Seleccion("Gales","Gareth Bale"),Seleccion("Argentina","Lionel Messi"),Seleccion("Arabia Saudita","Salman Al-Fraj")
        , Seleccion("Mexico","Andres Guardado"),Seleccion("Polonia","Robert Lewandoski"),Seleccion("Francia","Hugo Lloris"),
        Seleccion("Dinamarca","Simon Kjaer"),Seleccion("Tunez","Youssef Msakni"),Seleccion("Australia","Mathew Ryan"), Seleccion("España","Sergio Busquets")
        , Seleccion("Alemania","Manuel Nauer"), Seleccion("Japon","Maya Yoshida"), Seleccion("Costa Rica","Bryan Ruiz"), Seleccion("Belgica","Eden Hazard")
        , Seleccion("Canada","Atiba Hutchinson"), Seleccion("Marruecos","Romain Saiss"), Seleccion("Croacia","Luka Modric"),Seleccion("Brasil","Thiago Silva"),
        Seleccion("Serbia","Dusan Tadic"), Seleccion("Suiza","Graint Xhaka"), Seleccion("Camerun","Vincent Aboubakar"),Seleccion("Portugal","Cristiano Ronaldo"),
        Seleccion("Ghana","Andre Ayew"), Seleccion("Uruguay","Diego Godin"), Seleccion("Corea Del Sur","Son Heung-Min")]


        self.lista_partidos=[
        Partido("AAA-1", date(2022,11,20), time(11,00), "Pendiente", self.lista_selecciones[0], self.lista_selecciones[2],-1,-1), 
        Partido("AAB-1",date(2022,11,21),time(8,00),"Pendiente",self.lista_selecciones[4],self.lista_selecciones[5],-1,-1),
        Partido("AAA-2",date(2022,11,21),time(11,00),"Pendiente",self.lista_selecciones[1],self.lista_selecciones[3],-2,-1),
        Partido("AAA-3",date(2022,11,22),time(11,00),"Finalizado",self.lista_selecciones[8],self.lista_selecciones[10],2,1)]

        self.lista_pronosticos=[Pronostico(self.lista_partidos[3], 2, 4, self.lista_usuarios[0])]

       

#Registro y validación de usuario

    def buscar_usuario(self, ced):
        usu_buscado = None
        for usu in self.lista_usuarios:
            if usu.cedula==ced:
                usu_buscado=usu
                break
                
        return usu_buscado

    def registrar_usuario(self, ced, nom, ape, fecha_nac):
        ok = False
        usu = self.buscar_usuario(ced)

        if usu == None:
            nuevo_usuario = Usuario(ced,nom,ape,fecha_nac)
            self.lista_usuarios.append(nuevo_usuario)
            ok = True
        
        return ok

    def buscar_partido(self,cod):
        part_buscado = None
        for part in self.lista_partidos:
            if part.codigo==cod:
                part_buscado=part
                break
        
        return part_buscado
        
    def pronostico(self, par, gol1, gol2, usuario):
        ok = False
        usu = self.buscar_usuario(usuario.cedula)
        
        if usu != None:
            partido = self.buscar_partido(par)
            if partido != None:
                nuevo_pronostico = Pronostico(partido,gol1,gol2,usu)
                self.lista_pronosticos.append(nuevo_pronostico)

            ok = True
        
        return ok

    def buscar_estado_partido(self,est_par):
        est_par = None
        for estad in self.lista_partidos:
            if estad.estado_partido == estad:
                est_par == estad
                break
        return est_par


    def actualizar_puntos(self,partido):
        for pronostico in self.lista_pronosticos:
            if partido == pronostico.partido:
                if partido.goles_local == pronostico.goles1 and partido.goles_visitante == pronostico.goles2:
                    pronostico.usuario.puntos += 8 
                elif partido.goles_local > partido.goles_visitante and pronostico.goles1 > pronostico.goles2 or partido.goles_local < partido.goles_visitante and pronostico.goles1 < pronostico.goles2 or partido.goles_local == partido.goles_visitante and pronostico.goles1 == pronostico.goles2:
                    pronostico.usuario.puntos += 5 

    def partido(self,cod,goles_1,goles_2):
        ok = False
        partido = self.buscar_partido(cod)
        if partido != None:
            partido.goles_local =  goles_1
            partido.goles_visitante = goles_2
            partido.estado_partido = "Finalizado"
            self.actualizar_puntos(partido)
            ok = True
            return ok

    def obtener_partidos(self):
        return self.lista_partidos

    def posiciones_penca(self):
        lista_de_ranking=[]
        for usu in self.lista_usuarios:
            insertado = False
            if len(lista_de_ranking)==0:
                lista_de_ranking.append(usu)
            else:
                for usu2 in lista_de_ranking:
                    if usu.puntos >= usu2.puntos:
                        pos = lista_de_ranking.index(usu2)
                        lista_de_ranking.insert(pos,usu)
                        insertado=True
                        break
                if insertado==False:
                    lista_de_ranking.append(usu)


        return lista_de_ranking
