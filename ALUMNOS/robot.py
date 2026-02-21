
#* POO EN PY
# ┌──────────────────────┬─────────────────────────────────────────────────────┬────────────────────────────────────────────────┐
#*│      CONCEPTO        │                     DEFINICIÓN                      │             ANALOGÍA DEL MUNDO REAL            │
# ├──────────────────────┼─────────────────────────────────────────────────────┼────────────────────────────────────────────────┤
# │ Clase                │ Es la plantilla o molde. Define cómo será un  Obj   │ El plano de un arquitecto para una casa.       │
# │                      │                                                     │                                                │
# ├──────────────────────┼─────────────────────────────────────────────────────┼────────────────────────────────────────────────┤
# │ Objeto / Instancia   │ Es una copia real creada desde la clase.            │ Una casa específica construida con ese plano.  │
# ├──────────────────────┼─────────────────────────────────────────────────────┼────────────────────────────────────────────────┤
# │ Atributo             │ Son las características o datos que guarda un Obj   │ El color, metros cuadrados y pisos de la casa. │
# │                      │                                                     │ Variables que pertenecen al objeto             │
# ├──────────────────────┼─────────────────────────────────────────────────────┼────────────────────────────────────────────────┤
# │ Constructor          │ Método especial que se ejecuta al crear un Obj      │ El proceso de construir y equipar la casa.     │
# │                      │                                                     │                                                │
# ├──────────────────────┼─────────────────────────────────────────────────────┼────────────────────────────────────────────────┤
# │ Método               │ Son las acciones que puede realizar un objeto.      │ Abrir la puerta, encender las luces de la casa.│
# │                      │ Funciones que el objeto puede ejecutar              │                 (ej. encender, frenar).        │
# └──────────────────────┴─────────────────────────────────────────────────────┴────────────────────────────────────────────────┘

# Instanciar: El acto de crear un objeto específico a partir de la clase.
# Objeto: entidad que tiene "características" (atributos) y "habilidades" (métodos).

# * La Clase
# Se define con la palabra clave "class" seguida de un nombre en formato PascalCase 
# (primera letra de cada palabra en mayúscula). Por sí sola, la clase no hace nada; es solo el molde.

# def name(args):
#  pass
class Robot: #Declaracion de la clase
    #? Metodo constructor
    def __init__(self, nombre, tareas): 
        
        self.nombre = nombre
        self.tareas = tareas
        self.activo = True #No todo atributo pasa por el constructor, algunos pueden tener un valor predeterminado

    #? Método de la clase, todos esperan por parametro al menos el "self" que hace referencia al objeto mismo
    def saludar(self):
        print(f'Hola mi nombre es {self.nombre} y mi mision es {self.tareas}')
    
    def apagar(self):
        self.activo = False
        print(f'❌ La instancia con nombre: {self.nombre} fue apagad@.')
    
    def estado(self):
        estado_txt = '✅ Activ@!' if self.activo else '❌ Apagad@'
        print(f'[{estado_txt}] {self.nombre} - Tareas: {self.tareas}')


#* instanciar un objeto de la clase Robot
# edily = Robot('Robot-Edily', 'Programar con rapidez y eficiencia')
# brian = Robot('Robot-Brian', 'Programar con rapidez')

# mi_arturito = Robot(' 🤖 Arturito', 'Limpiar la oficina') #Hola mi nombre es Arturito y mi mision es Limpiar la oficina
# mi_arturito.saludar() #Hola mi nombre es Arturito y mi mision es Limpiar la oficina
# mi_arturito.estado()  #[✅ Activ@!]  🤖 Arturito - Tareas: Limpiar la oficina
# mi_arturito.apagar() #❌ La instancia con nombre:  🤖 Arturito fue apagad@.
# mi_arturito.estado() #[❌ Apagad@]  🤖 Arturito - Tareas: Limpiar la oficina


# mi_RD20 = Robot('Cocinar y limpiar', ' 🤖 RD20') #Hola mi nombre es  🤖 RD20 y mi mision es Cocinar y limpiar
# mi_RD20 = Robot(' 🤖 RD20', 'Cocinar y limpiar') #Hola mi nombre es  🤖 RD20 y mi mision es Cocinar y limpiar
# mi_RD20.estado() #[✅ Activ@!]  🤖 RD20 - Tareas: Cocinar y limpiar
# mi_RD20.apagar() #❌ La instancia con nombre:  🤖 RD20 fue apagad@.

