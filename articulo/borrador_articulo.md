Resumen

Este proyecto integra tres desarrollos realizados en el curso Lenguajes Interpretados: control de presión de gas, consulta de registros del analizador eléctrico Eastron SDM630 y optimización de búsqueda para alertas de sobrecorriente. La integración se organizó mediante módulos independientes, documentación y pruebas unitarias. Se verificó el funcionamiento de los módulos mediante siete pruebas automatizadas y se realizó una revisión de estilo con Pycodestyle. El propósito es facilitar el mantenimiento, la reutilización y la verificación del código en escenarios de aplicación industrial.

Introducción

El desarrollo de soluciones de programación aplicadas a procesos industriales requiere organización, claridad y confiabilidad. Las actividades integradas representan escenarios de medición, control y diagnóstico. Para consolidar las soluciones, se organizó el código en una estructura modular de Python, separando la lógica de cada tarea y reuniendo las pruebas en un directorio común. Esto facilita la lectura, el mantenimiento y la revisión de los componentes.

Metodología (ABR)

El trabajo se desarrolló mediante la integración y revisión de las soluciones individuales. Se organizaron los módulos de control de presión de gas, consulta de registros SDM630 y detección de sobrecorriente. Se utilizó GitHub para alojar el proyecto y registrar los cambios mediante commits. Se ejecutaron pruebas unitarias con unittest para verificar los comportamientos principales y se revisó la conformidad del código mediante Pycodestyle. La integración se verificó en un entorno local con Python.

Resultados y discusión

La integración se estructuró en los directorios modulos, tests y articulo, acompañados del archivo README y la configuración de Git. Se ejecutaron siete pruebas unitarias, con resultado satisfactorio (OK). También se ejecutó Pycodestyle sobre los módulos y las pruebas, sin reportes visibles de errores en la ejecución documentada.

En la Tarea 4 se reportaron previamente tiempos de 1,29 ms para la búsqueda original y 241 ns para la búsqueda optimizada con set, correspondientes a una mejora estimada de 99,9813 %. Estos valores son resultados previos y requieren una nueva medición reproducible sobre la integración para confirmar el rendimiento.

La estructura modular permite revisar cada escenario por separado, facilita las pruebas y mejora la mantenibilidad del proyecto.

Conclusiones

La integración permitió organizar tres soluciones en un proyecto Python común, con módulos separados y pruebas automatizadas. La ejecución de las siete pruebas y la revisión de estilo constituyen evidencias iniciales de verificación. La modularidad facilita el mantenimiento y futuras ampliaciones. Es necesario completar las mediciones de rendimiento en condiciones reproducibles y documentar la revisión cruzada del repositorio para finalizar la sustentación.

Reflexión DUA

La estructura modular, los nombres descriptivos y los mensajes legibles facilitan la comprensión del proyecto. La documentación y las pruebas ofrecen distintas formas de revisar y verificar el funcionamiento. La separación de módulos permite estudiar cada solución de forma independiente y favorece la participación y colaboración del equipo.