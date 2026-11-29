import unittest

from modulos.tarea2.control_presion_gas import controlar_presion_gas
from modulos.tarea3.registros_sdm630 import (
    consultar_registro,
    evaluar_alarma,
)
from modulos.tarea4.alertas_sobrecorriente import buscar_valor_critico


class TestTarea2ControlPresion(unittest.TestCase):
    def test_limita_lecturas(self):
        self.assertLessEqual(len(controlar_presion_gas()), 10)

    def test_presion_critica_aborta(self):
        estados = controlar_presion_gas(presion_inicial=6.0)
        self.assertEqual(estados[0]["accion"], "abortar_operacion")
        self.assertEqual(len(estados), 1)


class TestTarea3Registros(unittest.TestCase):
    def test_registro_conocido(self):
        self.assertIsNotNone(consultar_registro("0x0006"))

    def test_registro_desconocido(self):
        self.assertIsNone(consultar_registro("0x9999"))

    def test_umbral(self):
        self.assertIn("ALERTA", evaluar_alarma("0x0006", 101.0))
        self.assertIn("Normal", evaluar_alarma("0x0006", 99.0))


class TestTarea4Sobrecorriente(unittest.TestCase):
    def test_valor_registrado(self):
        self.assertTrue(buscar_valor_critico(30.2))

    def test_valor_no_registrado(self):
        self.assertFalse(buscar_valor_critico(99.0))


if __name__ == "__main__":
    unittest.main()
