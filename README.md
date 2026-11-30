# Proyecto integrado - Lenguajes Interpretados (Tarea 5)

Grupo base: `202037696_44` (confirmar nombre definitivo del grupo colaborativo).

Integración de los módulos de las tareas individuales:
- **Tarea 4:** optimización de búsqueda y detección de sobrecorriente.
- **Tarea 3:** diccionario de registros del analizador Eastron SDM630.
- **Tarea 2:** simulación de control de presión de gas natural.

## Estructura
- `modulos/tarea4/alertas_sobrecorriente.py`
- `modulos/tarea3/registros_sdm630.py`
- `modulos/tarea2/control_presion_gas.py`
- `tests/`: pruebas unitarias
- `articulo/`: borrador inicial del artículo técnico

## Ejecutar
Desde la raíz del proyecto:
```bash
python -m unittest discover -s tests -v
```

Ejecutar módulos individualmente:
```bash
python -m modulos.tarea4.alertas_sobrecorriente
python -m modulos.tarea3.registros_sdm630
python -m modulos.tarea2.control_presion_gas
```

## GitHub
Repositorio colaborativo del Grupo 44 para el desarrollo e integración de los módulos
correspondientes a la Tarea 5 de Lenguajes Interpretados. El proyecto integra los
desarrollos de las tareas anteriores mediante control de versiones y trabajo colaborativo.

## Nota técnica
Los umbrales del SDM630 son los valores propuestos en la actividad, no ajustes
universales de protección. Las simulaciones no sustituyen pruebas ni validación
de seguridad en hardware industrial real.
