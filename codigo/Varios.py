def nuevoTema(tema):
  print(f"================== {tema} ============")
def menu():
  opcion = -1
  while not opcion == 0: # evalua una condicion mientras la evaluacion sea cierta, puede ser que nuca lo haga # do-while puede que lo haga


   print("======================================")

   print("bienvenido a esta tienda de frutas")

   print("=============================================0")

   print("elige una opcion")
   print("1. juego de naranja")
   print("2. juego de guayaba")
   print("3. juego de zanhoria")
   print("4. juego de jugo de fresa")
   print("0. salir")

   print("elige una opcion")

   opcion = int (input())
  
   print(f"opcion elegida:{opcion}")
   evaluar_opcion_1(opcion)

def evaluar_opcion_1(opcion):   
  if opcion == 1:
   print("preparando jugo de naranja")
  elif opcion == 2:
   print("preparando jugo de guayaba")
  elif opcion == 3:
    print("preparando jugo de zanahoria")
  elif opcion == 4:
    print("preparando jugo de fresa")
  else:
    pass
  a = input()

def evaluar_opcion_2(opcion):
   match opcion:
    case 1:
     print("preparando jugo de naranja")
    case 2:
     print("preparando jugo de guayaba")
    case 3:
     print("preparando jugo de zanahoria")
    case 4: 
     print("preparando jugo de naranja")   
    case _:
     pass

def factorial(numero):
  resultado = 1
  for i in range(1, numero + 1):
    resultado= resultado * i
  return resultado 
  
  