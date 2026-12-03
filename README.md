### Fiananzas, ingresos y egresos

## Resumen
Este documento describe el desarrollo de "Mis Finanzas", una aplicación web para
registrar ingresos y egresos por categoría y fecha, calcular el balance de un
periodo y visualizar la distribución del dinero con gráficas de pastel. La
aplicación se implementó como una página única (HTML + JavaScript) y se publicó
en Streamlit Community Cloud mediante una envoltura en Python. Los datos se
guardan en el navegador de cada usuario. Se presentan el problema, los
objetivos, la solución con su evidencia, las conclusiones y los pasos para
reproducir el proyecto.

## Introducción

### Problema
Llevar el control de los ingresos y egresos personales suele hacerse de forma
desordenada (notas, memoria, hojas sueltas), lo que dificulta saber en qué se
gasta el dinero y cuál es el balance real de cada mes. Además, muchas
herramientas existentes exigen crear una cuenta o enviar los datos financieros
a un servidor, lo que no siempre es deseable.

### Objetivos
**Objetivo general:** Desarrollar una aplicación accesible desde PC y celular
que permita registrar y analizar ingresos y egresos personales.

**Objetivos particulares:**
1. Permitir registrar movimientos con monto, categoría, fecha y descripción.
2. Permitir crear, renombrar y eliminar categorías propias.
3. Calcular el balance por mes, año, rango de fechas o total.
4. Visualizar los datos con gráficas de pastel (ingresos vs. egresos y
   desglose por categoría).
5. Garantizar la privacidad y la portabilidad de los datos (almacenamiento
   local, exportación e importación de respaldos).
