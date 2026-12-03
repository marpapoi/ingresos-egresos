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

### Solución y evidencia

**Repositorio:** https://github.com/marpapoi/ingresos-egresos
**Aplicación publicada:** https://mis-finanzas-ingresos-egresos.streamlit.app

### Arquitectura y decisiones técnicas
| Decisión | Justificación |
|---|---|
| Aplicación completa en un solo `index.html` (HTML + JavaScript) | Funciona sin instalar nada ni depender de un servidor; basta abrir el archivo en un navegador. |
| Gráfica de pastel en SVG generado con JavaScript, sin librerías | Evita dependencias externas. Cada rebanada se calcula con trigonometría (ángulo = proporción × 2π) y las categorías que exceden la paleta de 8 colores se agrupan en "Otros". |
| Montos guardados en centavos (enteros) | Evita errores de redondeo de la aritmética de punto flotante al sumar. |
| Almacenamiento en `localStorage` (clave `misFinanzas.v1`) | Los datos no salen del dispositivo, lo que protege la privacidad y evita mantener una base de datos. |
| Exportar/importar `.json` y exportar `.csv` | Compensa que `localStorage` es local a cada navegador: permite migrar datos entre dispositivos y abrirlos en Excel. |
| Validación y escape de datos (`normalize`, `esc`, protección en CSV) | Evita datos corruptos, inyección de HTML y ejecución de fórmulas al abrir el CSV en Excel. |
| `app.py` sirve `index.html` con `st.iframe` y CSS que oculta la interfaz de Streamlit | Streamlit se usa solo como contenedor de despliegue: la app ocupa toda la pantalla y mantiene su propio scroll. La lógica y los datos siguen en el navegador. |

### Funcionalidades implementadas
- Registro de movimientos y gestión de categorías.
- Balance por periodo y gráficas de pastel.
- Lista con filtros, búsqueda, edición y "Deshacer" al borrar.
- Respaldo en `.json` y exportación a `.csv`.

### Evidencia: prueba de portabilidad de datos
Como los datos viven en el navegador, la versión local (`index.html` abierto
desde el disco) y la versión publicada tienen almacenamientos independientes. Se
comprobó que el respaldo permite unirlos sin perder información:

1. **App local:** se registraron un salario de $3,800 y un gasto en ropa de
   $300; balance de $3,500.
   ![App local](evidencia/01-local-movimientos.jpeg)
2. **Exportar respaldo** desde los Ajustes de la app local.
   ![Exportar](evidencia/02-local-exportar.jpeg)
   ![Archivo de respaldo](evidencia/03-archivo-respaldo.jpeg)
3. **App publicada en Streamlit**, con datos distintos: un ingreso de negocio de
   $6,794 y un gasto de salud de $468; balance de $6,326.
   ![Antes de importar](evidencia/04-streamlit-antes.jpeg)
4. **Importar y combinar** el respaldo en la app publicada.
   ![Importar](evidencia/05-streamlit-importar.jpeg)
5. **Resultado:** 4 movimientos, ingresos de $10,594, egresos de $768 y balance
   de $9,826, que coincide con la suma de ambos conjuntos ($3,500 + $6,326).
   ![Después de importar](evidencia/06-streamlit-despues.jpeg)
6. **Gráfica de pastel** con los datos combinados: egresos 7 % e ingresos 93 %.
   ![Gráfica de pastel](evidencia/07-grafica-pastel.jpeg)

Las pruebas se hicieron en Chrome de escritorio (Windows) y en un celular
IPhone 15 y Oppo a58, donde se abrió la versión publicada y se
importó un respaldo exportado desde la PC.

## Conclusiones

**Generales:** Se logró una aplicación funcional que cubre el registro, el
balance y la visualización de finanzas personales, usable desde el navegador
sin cuentas ni servidores, tanto abriendo el archivo como en su versión
publicada.

**Particulares:**
- El almacenamiento local simplifica la arquitectura y protege la privacidad,
  pero implica que cada navegador tiene sus propios datos. La prueba de
  portabilidad lo muestra: la versión local y la publicada tenían información
  distinta, y el respaldo con "Importar y combinar" las unió sin pérdidas.
- Dibujar la gráfica en SVG sin librerías mantuvo la aplicación ligera y en un
  solo archivo, a cambio de calcular manualmente los ángulos y la interacción.
- Streamlit se utilizó únicamente como contenedor de publicación; la lógica
  de la aplicación no depende de él.
- [Trabajo futuro: sincronización automática entre dispositivos, presupuestos
  por categoría, gráficas por mes. Deja las que te parezcan reales.]

## Reproducibilidad

**Requisitos:** un navegador moderno (Chrome, Edge, Firefox o Safari). Para la
opción con Streamlit, además, Python 3.10 o superior (se usó Python 3.12) y `git`.

**Dependencias** (`requirements.txt`): `streamlit>=1.68,<2`. No hay más
dependencias de Python; `index.html` no usa librerías externas.

**Opción 1: sin instalar nada**
Abrir `index.html` en el navegador.

**Opción 2: con Streamlit (local)**
```bash
git clone https://github.com/marpapoi/ingresos-egresos.git
cd ingresos-egresos
python -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Streamlit abrirá la app en `http://localhost:8501`.
![Ejecución local](evidencia/08-terminal-streamlit-local.jpeg)
![App en localhost](evidencia/09-streamlit-local.jpeg)

**Opción 3: ya publicada**
https://mis-finanzas-ingresos-egresos.streamlit.app
