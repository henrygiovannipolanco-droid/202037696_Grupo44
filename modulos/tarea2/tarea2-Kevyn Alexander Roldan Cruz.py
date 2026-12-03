
sistema_activo = True
temperatura = 116 # Valor de prueba

print("--- INICIO ---")

while sistema_activo:
    if temperatura > 130:
        print(f"Temperatura actual: {temperatura}°C")
        print("ALERTA CRÍTICA: Parada de emergencia por sobretemperatura.")
        sistema_activo = False
        
    elif temperatura < 115:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Calentando autoclave")
        temperatura += 2
        
    elif 115 <= temperatura <= 121:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Fase estable de esterilización")
        temperatura += 1
        
    else:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Enfriamiento activo")
        temperatura -= 3

print("--- SISTEMA APAGADO ---")