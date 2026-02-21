from robot import Robot
#*  1 declaramos la clase
class FlotaDeRobots:
    #*  2 creamos el constructor
    def __init__(self, nombre_empresa):
        self.nombre_empresa = nombre_empresa
        self.robots = [] # append()
    #*  2 creamos el resto de los metodos (acciones)
    
    def agregar_robot(self, nombre, tareas):
        nuevo_robot = Robot(nombre, tareas)
        self.robots.append(nuevo_robot)
        print(f' ➕ un nuevo robot 🤖 se ha agregado a la flota: {nombre}')
        
    def saludar_todos_activos(self):
        activos = [r for r in self.robots if r.activo]
        print(f'/n {self.nombre_empresa} tiene {len(activos)} robpts activos')
        for r in activos:
            r.saludar()
    def mostrar_estado(self):
        print(f'/n ESTADO DE LA FLOTA {self.nombre_empresa}')
        print('----' * 50)
        for r in self.robots:
            r.estado()
        print('----' * 50)
    
    def apagar_por_nombre(self, nombre):
        for r in self.robots:
            if r.nombre == nombre:
                r.apagar()
                return #* se sale del metodo para evitar iterar de mas.
        print(f'❌ No se encontró ningún robot con el nombre: {nombre}')
    
    def resumen(self):
        total = len(self.robots)
        activos =sum(1 for r in self.robots if r.activo) 
        print(f'/n 📊 RESUMEN DE LA FLOTA {self.nombre_empresa} Tiene {total} robots de los cuales {activos} estan activos')

# --------------------------------
#* PROGRAMA PRINCIPAL
# --------------------------------
print('🚀 Iniciando programa de gestión de flota de robots...')
    
#* instanciamos la clase FlotaDeRobots
    
flota = FlotaDeRobots('TechBots Inc.')
    
# def agregar_robot(self, nombre, tareas):
    
flota.agregar_robot('Arturito', 'Limpiar la oficina')
flota.agregar_robot('R3030', 'Cocinar y limpiar')
flota.agregar_robot('R2D2', 'Asistente personal')
flota.agregar_robot('Robotina', 'Traducción y protocolo')   
flota.agregar_robot('Eva', 'Exploración espacial')   

flota.saludar_todos_activos()  #/n TechBots Inc. tiene 5 robpts activos

flota.apagar_por_nombre('Arturito') #❌ La instancia con nombre: Arturito fue apagad@.

flota.saludar_todos_activos()  #/n TechBots Inc. tiene 4 robpts activos

flota.mostrar_estado()

flota.resumen() #/n 📊 RESUMEN DE LA FLOTA TechBots Inc. Tiene 5 robots de los cuales 4 estan activos
    
    
    
# # instancia 
# flota_1 = FlotaDeRobots('TechBots Inc.')
# flota_1.agregar_robot(' 🤖 Arturito', 'Limpiar la oficina')
# flota_1.agregar_robot(' 🤖 Arturito 2', 'Limpiar la oficina')
# flota_1.agregar_robot(' 🤖 Arturito 3', 'Limpiar la oficina')

# # !flota_1.saludar()
# #* [1, 2].append(8)
# #! [1, 2].agregalo(8)