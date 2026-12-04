# ESCENARIO 3: Diccionario corregido y script de consulta directa
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Holding"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

intentos_maximos = 3
intentos = 0

while intentos < intentos_maximos:
    reg = input("Ingrese la dirección hexadecimal del registro (0x01, 0x03, 0x09): ").strip()
    
    # Consulta segura utilizando el método .get()
    info = modbus_tuf.get(reg)
    
    if info:
        print(f"\nRegistro encontrado: {reg}")
        print(f"  - Unidad: {info.get('unit')}")
        print(f"  - Multiplicador: {info.get('multiplier')}")
        print(f"  - Tipo Modbus: {info.get('modbus_type')}\n")
        break
    else:
        intentos += 1
        print(f"El registro '{reg}' no existe en el mapa. Intentos restantes: {intentos_maximos - intentos}\n")
        
if intentos == intentos_maximos:
    print("Límite de intentos de consulta alcanzado.")