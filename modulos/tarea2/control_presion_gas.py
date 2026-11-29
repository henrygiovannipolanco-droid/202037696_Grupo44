"""Simulacion de control de presion para una red de gas natural."""


def controlar_presion_gas(presion_inicial=1.0, max_lecturas=10):
    """Simula control por rangos y devuelve el historial de estados."""
    presion = presion_inicial
    historial = []

    for lectura in range(max_lecturas):
        estado = {
            "lectura": lectura + 1,
            "presion_bar": round(presion, 2),
            "accion": "",
        }

        if presion >= 6.0:
            estado["accion"] = "abortar_operacion"
            historial.append(estado)
            break
        elif presion < 2.0:
            estado["accion"] = "inyectar_gas"
            presion += 0.5
        elif presion <= 4.5:
            estado["accion"] = "flujo_normal"
            presion += 0.1
        else:
            estado["accion"] = "abrir_escape"
            presion -= 0.8

        historial.append(estado)

    return historial


if __name__ == "__main__":
    for estado in controlar_presion_gas():
        print(
            f"Lectura {estado['lectura']}: "
            f"{estado['presion_bar']:.1f} Bar - {estado['accion']}"
        )
