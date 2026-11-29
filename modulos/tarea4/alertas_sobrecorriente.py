"""Busqueda optimizada y simulacion de alertas de sobrecorriente."""

historial_lecturas = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
lecturas_registradas = set(historial_lecturas)
limite_corriente = 25.0


def buscar_valor_critico(valor):
    """Verifica si el valor esta registrado y supera el umbral."""
    existe = valor in lecturas_registradas

    if existe and valor > limite_corriente:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA "
            "SUBESTACION: EL VALOR SUPERA LOS LIMITES"
        )

    return existe


if __name__ == "__main__":
    print("Consulta 30.2:", buscar_valor_critico(30.2))
    print("Consulta 20.0:", buscar_valor_critico(20.0))
    print("Consulta 99.0:", buscar_valor_critico(99.0))
