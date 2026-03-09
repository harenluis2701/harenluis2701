#CARLOS CASTRO
#HAREN SILVA
#MARIA NORIEGA
#CLAN 8 COHORTE 5

saldo = 1000

pin_secreto = "0431"
intentos = 3
ingreso_exitoso = False

print("--- Bienvenido a TechBank Riwi Digital ---")

while intentos > 0:
    pin = input("Ingresa tu PIN de 4 números: ")
    
    if pin == pin_secreto:
        print("¡PIN correcto!")
        ingreso_exitoso = True
        break # Rompe el bucle porque ya adivinó el PIN
    else:
        intentos = intentos - 1
        print("PIN incorrecto. Te quedan", intentos, "intentos.")

if ingreso_exitoso == False:
    print("Demasiados intentos fallidos. El sistema se cerrará.")
    
else:
    opcion = "0"
    
    while opcion != "4":
        print("\n--- MENÚ ---")
        print("1. Consultar saldo")
        print("2. Retirar dinero")
        print("3. Depositar dinero")
        print("4. Salir")
        
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            print("Tu saldo actual es: $", saldo)
            
        elif opcion == "2":
            texto_monto = input("¿Cuánto quieres retirar?: ")
            
            if texto_monto.isdigit():
                monto = int(texto_monto) # Convertimos el texto a número
                
                if monto <= 0:
                    print("Error: No puedes retirar 0 o números negativos.")
                elif monto > saldo:
                    print("Error: No tienes suficiente dinero.")
                else:
                    saldo = saldo - monto
                    print("Retiro exitoso. Tu nuevo saldo es: $", saldo)
            else:
                print("Error: Por favor escribe solo números.")
                
        elif opcion == "3":
            texto_monto = input("¿Cuánto quieres depositar?: ")
            
            if texto_monto.isdigit():
                monto = int(texto_monto)
                
                if monto <= 0:
                    print("Error: No puedes depositar 0 o números negativos.")
                else:
                    saldo = saldo + monto
                    print("Depósito exitoso. Tu nuevo saldo es: $", saldo)
            else:
                print("Error: Por favor escribe solo números.")
                
        elif opcion == "4":
            print("Gracias por usar el cajero. ¡Adiós!")
            
        else:
            print("Opción incorrecta. Por favor elige 1, 2, 3 o 4.")
