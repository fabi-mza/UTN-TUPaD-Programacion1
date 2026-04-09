# Ejercicio 1 - Caja de Kiosco

print("--- CAJA DE KIOSCO ---")
# 1. Pedir nombre del cliente y validar
nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese el nombre del cliente (solo letras): ").capitalize()
    if not nombre.isalpha():
        print("Error: El nombre no puede estar vacio y solo debe tener letras.")

# 2. Pedir cantidad de productos a comprar y validar
cant_str = ""
while True:
    cant_str = input("Ingrese cantidad de productos a comprar: ")
    if cant_str.isdigit() and int(cant_str) > 0:
        cantidad = int(cant_str)
        break
    print("Error: Debe ingresar un número entero positivo mayor a 0.")

# Inicialización de acumuladores. Producto con o sin descuento:
total_con_desc = 0.0
total_sin_desc = 0.0

# 3. Procesar cada producto
for i in range(1, cantidad + 1):
    
    # Validamos el precio
    precio_str = ""
    while not precio_str.isdigit():
        precio_str = input(f"Producto {i} - Precio: ")
        if not precio_str.isdigit():
            print("Error: Ingrese un precio válido (número entero).")
    precio = int(precio_str)

    #Validamos descuento S/N
    tiene_desc = ""
    while tiene_desc not in ["s", "n"]:
        tiene_desc = input("¿Tiene descuento? (S/N): ").lower()
        if tiene_desc not in ["s", "n"]:
            print("Error: Ingrese s o n.")
    
    # Calculos descuentos
    total_sin_desc += precio
    if tiene_desc == "s":
        total_con_desc += precio * 0.90 # Se aplica el 10% de descuento
    else:
        total_con_desc += precio

# 4. Se muestran resultados:
ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print("----------------")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: $ {total_sin_desc:.2f}")
print(f"Total con descuentos: $ {total_con_desc:.2f}")
print(f"Ahorro total: $ {ahorro:.2f}")
print(f"Promedio por producto: $ {promedio:.2f}")
print("================")


# Ejercicio 2 - Acceso al Campus y Menú Seguro
# Definir Credenciales

print("--- ACCESO AL CAMPUS ---")
usuario = "alumno"
clave = "python123"
intentos = 1
intentos_max = 3
acceso = False

# Ingreso al Sistema
while intentos <= intentos_max and not acceso:
    print(f"Intento {intentos} de {intentos_max}.")
    usuario_ingresado = input("Ingrese Usuario: ")
    clave_ingresada = input("Ingrese Clave: ")

    if usuario_ingresado == usuario and clave_ingresada == clave:
        acceso = True
        print("Acceso correctamente.")
    else:
        print("Error: Usuario o Clave Incorrectas.")
        intentos += 1

# Control de bloqueo
if not acceso:
    print("Cuenta bloqueada")
else:
    opcion = "" # Menú principal
    while opcion != "4":
        print("--- Menú Campus ---")
        print("1) Ver estado de Inscripción.")
        print("2) Cambiar clave.")
        print("3) Mensaje motivacional.")
        print("4) Salir.")

        opcion = input("Elija una opción: ")

        if not opcion.isdigit(): # Validación lo que ingresa es usuario es número?
            print("Error: debe ingresar un número válido (del 1 al 4).")
            continue

        if opcion not in ["1", "2", "3", "4"]: # Validación
            print("Error: opción fuera de rango.")
            continue

        if opcion == "1": # Estado de Inscrpción
            print("Estado: Inscripto.")

        elif opcion == "2": # Cambio de clave
            nueva_clave = input("Nueva clave (mínimo 6 caracteres): ")
            if len(nueva_clave) < 6:
                print("Error: la clave debe tener al menos 6 caracteres.")
            else:
                confirmacion = input("Confirme su nueva clave: ")
                if nueva_clave == confirmacion:
                    clave = nueva_clave
                    print("La clave se cambió con éxito.")
                else:
                    print("Error: las claves no coinciden.")

        elif opcion == "3": # Mensaje motivacional
            print("Mensaje: El esfuerzo al final trae su recompensa.")

        elif opcion == "4": # Se sale del sistema
            print("Se salió del sistema.")
print("================")


# Ejercicio 3 - Agenda de turnos con nombres
# Iniciando variables

print("--- AGENDA DE TURNOS ---")
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

# Validacion nombre operador
operador = input("Ingrese nombre del operador: ")
while not operador.isalpha():
    print("Error: El nombre solo debe tener letras.")
    operador = input("Nombre del operador: ")

# Menú principal
opcion = ""
while opcion != "5":
    print(f"Sr./Sra. {operador}. Seleccionar una opción (del 1 al 5): ")
    print("1) Reservar un turno.")
    print("2) Cancelar turno.")
    print("3) Ver agenda del día.")
    print("4) Ver resumen general.")
    print("5) Cerrar sistema.")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: Debe ingresar un número del 1 al 5.")
        continue

    # Reserva de turno
    if opcion == "1":
        dia = input("Día (1 = Lunes / 2 = Martes): ")
        while dia not in ["1", "2"]:
            dia = input("Día inválido.")
        
        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            paciente = input("Nombre inválido (solo letras): ")

        if dia == "1": #Verificar si está repetido
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error: El paciente ya tiene un turno asignado este día.")
            # Busca primer lugar libre
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno asignado el Lunes en el 1° turno.")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno asignado el Lunes en el 2° turno.")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno asignado el Lunes en el 3° turno.")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno asignado el Lunes en el 4° turno.")
            else:
                print("Sin cupos para el día Lunes.")

        else: #Día martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error: El paciente ya tiene un turno asignado este día.")
            # Busca primer lugar libre
            elif martes1 == "":
                martes1 = paciente
                print("Turno asignado el Martes en el 1° turno.")
            elif martes2 == "":
                martes2 = paciente
                print("Turno asignado el Martes en el 2° turno.")
            elif martes3 == "":
                martes3 = paciente
                print("Turno asignado el Martes en el 3° turno.")
            else:
                print("Sin cupos para el día Martes.")

    # Cancelación de turno
    elif opcion == "2":
        dia = input("Ingrese día a cancelar (1 = Lunes / 2 = Martes): ")
        paciente = input("Nombre del paciente: ")

        cancelado = False
        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                cancelado = True
            elif lunes2 == paciente:
                lunes2 = ""
                cancelado = True
            elif lunes3 == paciente:
                lunes3 = ""
                cancelado = True
            elif lunes4 == paciente:
                lunes4 = ""
                cancelado = True

        elif dia == "2":
            if martes1 == paciente:
                martes1 = ""
                cancelado = True
            elif martes2 == paciente:
                martes2 = ""
                cancelado = True
            elif martes3 == paciente:
                martes3 = ""
                cancelado = True

        if cancelado:
            print(f"Turno de {paciente} cancelado.")
        else:
            print("Paciente no encontrado.")

    # Ver agenda del día
    elif opcion == "3":
        dia = input("Día que desea visualizar (1 = Lunes / 2 = Martes): ")
        if dia == "1":
            if lunes1 != "":
                print(f"1) {lunes1}.")
            else:
                print("1) (Libre).")
            
            if lunes2 != "":
                print(f"2) {lunes2}.")
            else:
                print("2) (Libre).")
            
            if lunes3 != "":
                print(f"3) {lunes3}.")
            else:
                print("3) (Libre).")
            
            if lunes4 != "":
                print(f"4) {lunes4}.")
            else:
                print("4) (Libre).")
            
        elif dia == "2":
            if martes1 != "":
                print(f"1) {martes1}.")
            else:
                print("1) (Libre).")
            
            if martes2 != "":
                print(f"2) {martes2}.")
            else:
                print("2) (Libre).")
            
            if martes3 != "":
                print(f"3) {martes3}.")
            else:
                print("3) (Libre).")

    # Resumen general
    elif opcion == "4":
        # inicializamos contadores para lunes en cero
        ocup_lu = 0

        # Revisamos cada variable por separado
        if lunes1 != "":
            ocup_lu += 1
        if lunes2 != "":
            ocup_lu += 1
        if lunes3 != "":
            ocup_lu += 1
        if lunes4 != "":
            ocup_lu += 1

        # El resto son los libres (total de cupos - ocupados)
        disp_lu = 4 - ocup_lu

        #Hacemos lo mismo para el día martes
        ocup_ma = 0

        # Revisamos cada variable por separado
        if martes1 != "":
            ocup_ma += 1
        if martes2 != "":
            ocup_ma += 1
        if martes3 != "":
            ocup_ma += 1
        
        # El resto son los libres (total de cupos - ocupados)
        disp_ma = 3 - ocup_ma

        #Mostramos los resultados
        print(f"Lunes: {ocup_lu} turnos ocupados / {disp_lu} tunos libres.")
        print(f"Martes: {ocup_ma} turnos ocupados / {disp_ma} tunos libres.")
        
        # Comparación entre los días, para ver que día tiene más trabajo
        if ocup_lu > ocup_ma:
            print("Día con más turnos: Lunes.")
        elif ocup_ma > ocup_lu:
            print("Día con más turnos: Martes.")
        else:
            print("Empate en cantidades de turnos o ambos días están vacios.")
    
    #Cerramos sistema
    else:
        print("El sistema se cerró.")
print("================")

# Ejercicio 4 - Escape Room: La Bóveda
# Iniciamos variables

print(" --- ESCAPE ROOM: LA BÓVEDA ---")
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0 #contador para la regla anti-spam

# Validacion del agente.
nombre = input("Ingrese nombre del agente: ")
while not nombre.isalpha():
    print("Error: El nombre ingresado solo debe contener letras.")
    nombre = input("Ingrese nombre del agente: ")

print(f"Bienvenido {nombre} a la bóbeda.")

# Bucle del juego
# El juego sigue mientras: energía y tiempo sean > 0, falten cerraduras y la alarma no bloquee.
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    # Verificación de bloqueo por alarma
    if alarma and tiempo <= 3:
        print("Sistema Bloqueado")
        break

    # Mostrar estado Actual
    print("-" * 20)
    print(f"Estado: Energía: {energia}. Tiempo: {tiempo}. Cerraduras: {cerraduras_abiertas}/3.")
    
    if alarma == True:
        texto_alarma = "ACTIVA"
    else:
        texto_alarma = "APAGADA"
    print(f"Alarma: {texto_alarma}. Código Hackeo: [{codigo_parcial}].")
    print("-" * 20)

    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energia, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")

    opcion = input("Acción: ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        opcion = input("Error: Elija opción 1, 2 o 3: ")
    
    #Opción 1
    if opcion == "1":
        forzar_seguidos += 1
        energia -= 20
        tiempo -= 2

        #Regla anti-spam (3 veces seguidas)
        if forzar_seguidos >= 3:
            alarma = True
            print("La Cerradura se trabó. Alarma activada.")
        else:
            #Riesgo de alarma por baja energía
            if energia < 40:
                print("Advertencia. Poca energía, riesgo de activar alarma.")
                n_riesgo = input("Elija un número de seguridad (1-3): ")
                while not n_riesgo.isdigit() or n_riesgo not in ["1", "2", "3"]:
                    n_riesgo = input("Seleccione opción 1, 2 o 3: ")
                
                if n_riesgo == "3":
                    alarma = True
                    print("Alarma activada. Error de pulso.")
            
            #Si despues de todo no hay alarma, abre la cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura abierta con éxito.")

    # Opción 2
    elif opcion == "2":
        forzar_seguidos = 0 #rompe la racha de forzar
        energia -= 10
        tiempo -= 0

        print("Hackeando...")
        for i in range(1, 5):
            print(f"Paso {i} del proceso...")
            codigo_parcial += "A"

        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                codigo_parcial = "" #Se limpia el código al usarlo
                print("Código completo. Una cerradura se abrió remotamente.")
            else:
                print("Panel Hackeado, pero ya no quedan cerraduras.")

    # Opción 3
    elif opcion == "3":
        forzar_seguidos = 0 #rompe la racha de forzar
        tiempo -= 1
        recuperacion = 15

        if alarma:
            print("Es dificil descansar con la alarma sonando...")
            energia -= 10 #penalización extra
        
        energia += recuperacion
        if energia > 100:
            energia = 100
        print(f"Has descansado. Energía actual: {energia}.")

# Condiciones de Fin de juego
print("=" * 20)
if cerraduras_abiertas == 3:
    print(f"Victoria. El Agente {nombre} ha abierto la bóveda.")
elif energia <= 0:
    print("Derrota. Te has quedado sin energía.")
elif tiempo <= 0:
    print("Derrota. Se te agotó el tiempo.")
else:
    print("Juego Terminado.")
print("=" * 20)

# Ejercicio 5 - Escape Room: La Arena del Gladiador
#Inicialización y validacion del usuario .isalpha()

print("--- ESCAPE ROOM: LA ARENA DEL GLADIADOR ---")
nom_valido = False
nom_jugador = ""

while not nom_valido:
    nom_jugador = input("Ingrese nombre del Gladiador: ")
    if nom_jugador.isalpha():
        nom_valido = True
    else:
        print("Error: Solo se permiten letras")

#Iniciamos las variables
vida_gladiador = 100      # int
vida_enemigo = 100        # int
pociones = 3              # int
ataque_pesado = 15        # int
ataque_enemigo = 12       # int
turno_gladiador = True    #booleano

print("--- BIENVENIDOS A LA ARENA ---")
print(f"--- Inicio del Combate: {nom_jugador} vs El Enemigo ---")

#Paso 3: El ciclo de combate
while vida_gladiador > 0 and vida_enemigo > 0:
    # mostrar estado actual
    print(f"{nom_jugador}: {vida_gladiador} HP vs Enemigo: {vida_enemigo} HP | Pociones: {pociones}.")
    print("Elige una acción (1, 2 o 3): ")
    print("1. Ataque Pesado.")
    print("2. Ráfaga Veloz.")
    print("3. Curar.")

    #Validacion del menú
    opcion_valida = False
    opcion = ""

    while not opcion_valida:
        opcion = input("Ingrese la opción: ")
        if opcion.isdigit():
            if opcion == "1" or opcion == "2" or opcion == "3":
                opcion_valida = True
            else:
                print("Error: Elegir 1, 2 o 3.")
        else:        
            print("Error: ingrese un número válido.")

    #Según acciones del jugador
    if opcion == "1":
        #Acción A: Ataque Pesado
        danio_final = float(ataque_pesado)
        if vida_enemigo < 20:
            danio_final = ataque_pesado * 1.5    # resultado float
            print("Golpe Crítico.")
        
        vida_enemigo -= int(danio_final)          # restamos en int
        print(f"Atacaste al enemigo por {danio_final} puntos de daño.")
    
    elif opcion == "2":
        #Acción B: Ráfaga Veloz
        print(">> Inicias unas ráfagas de golpes.")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño.")

    elif opcion == "3":
        #Acción C: Curar
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print("Has usado una poción. Recuperas 30 HP.")
        else:
            print("No te quedan pociones. Pierdes el turno.")
    
    #Turno del Enemigo
    #Solo ataca si sigue vivo (el enemigo), despues del turno del jugador
    if vida_enemigo > 0:
        vida_gladiador -= 12
        print(f">> El Enemigo te atacó por 12 puntos de daño.")
    
    print("=" * 20)

# Paso 4: Fin del Juego
if vida_gladiador > 0:
    print(f"¡Victoria! {nom_jugador} ha ganado la batalla.")
else:
    print("¡Derrota!. Has caído en combate.")

print("=" * 20)