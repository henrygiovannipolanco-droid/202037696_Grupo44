from typing import List

# Lecturas simuladas del sensor RTD PT100 (10,000 elementos)
TEMPERATURAS_CALDERA: List[float] = [
    110.5,
    112.3,
    115.8,
    111.2,
    118.4
] * 2000


def filtrar_ruido_termico(lecturas: List[float]) -> List[float]:
    """
    Calcula el promedio acumulado de lecturas térmicas sin recomputar sumas.

    Args:
        lecturas (List[float]): Lista con los valores de temperatura en °C.

    Returns:
        List[float]: Lista de temperaturas filtradas con el promedio acumulado.
    """
    temperaturas_filtradas: List[float] = []
    suma_acumulada: float = 0.0

    for i, temperatura in enumerate(lecturas, start=1):
        suma_acumulada += temperatura
        promedio = suma_acumulada / i
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


if __name__ == "__main__":
    resultado = filtrar_ruido_termico(TEMPERATURAS_CALDERA)

    print(f"Total de lecturas procesadas: {len(resultado)}")
    print(f"Primeras 5 lecturas filtradas: {resultado[:5]}")
    print(f"Última lectura promedio: {resultado[-1]:.2f}°C")