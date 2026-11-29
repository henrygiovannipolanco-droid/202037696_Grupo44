"""Diccionario de registros de ejemplo para el analizador Eastron SDM630."""

REGISTROS_SDM630 = {
    "0x0000": {
        "variable": "voltaje",
        "phase": "L1",
        "data_format": "Float32 IEEE 754",
        "unit": "V",
        "alarm_threshold": 250.0,
    },
    "0x0006": {
        "variable": "corriente",
        "phase": "L1",
        "data_format": "Float32 IEEE 754",
        "unit": "A",
        "alarm_threshold": 100.0,
    },
    "0x0046": {
        "variable": "frecuencia",
        "phase": "Sistema",
        "data_format": "Float32 IEEE 754",
        "unit": "Hz",
        "alarm_threshold": 52.0,
    },
}


def consultar_registro(direccion):
    """Retorna los datos del registro o None si no existe."""
    return REGISTROS_SDM630.get(direccion)


def evaluar_alarma(direccion, valor):
    """Evalua valor contra el umbral didactico definido para el registro."""
    registro = consultar_registro(direccion)
    if registro is None:
        return "Registro no encontrado."

    if valor > registro["alarm_threshold"]:
        return "ALERTA: Umbral superado."
    return "Normal: Medicion dentro del umbral."


if __name__ == "__main__":
    print(consultar_registro("0x0006"))
    print(evaluar_alarma("0x0006", 105.0))
    print(consultar_registro("0x9999"))
