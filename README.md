# 💗 Mis Finanzas · Ingresos y Egresos

Aplicación sencilla para registrar **ingresos y egresos** por categoría y fecha, ver tu **balance** y una **gráfica de pastel**. Funciona en PC y en celular.

👉 **Úsala aquí:** https://mis-finanzas-ingresos-egresos.streamlit.app

## Qué incluye

- Registro de ingresos y egresos con monto, categoría, fecha y descripción.
- Categorías propias: crear, renombrar y eliminar.
- Balance del periodo (por mes, por año, todo o rango de fechas).
- Gráfica de pastel: *Ingresos vs Egresos*, *Egresos por categoría* e *Ingresos por categoría*.
- Lista de movimientos con filtros, búsqueda, edición y "Deshacer" al borrar.
- Respaldo: exportar/importar (`.json`) y exportar a Excel (`.csv`).

## ¿Dónde se guardan los datos?

En el **navegador de cada dispositivo** (`localStorage`). No se envían a ningún servidor, ni siquiera cuando la app está publicada en Streamlit.
Para pasar tus datos de la PC al celular: **Ajustes → Exportar respaldo** y luego **Importar y combinar** en el otro dispositivo.

## Cómo usarla

### Sin instalar nada
Abre `index.html` con Chrome, Edge, Firefox o Safari.

### Con Streamlit (local)
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Publicada en Streamlit Community Cloud
1. Entra a [share.streamlit.io](https://share.streamlit.io) con tu cuenta de GitHub.
2. **Create app → Deploy a public app from GitHub**.
3. Elige este repositorio, rama `main` y archivo principal `app.py`.
4. **Deploy**.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `index.html` | La aplicación completa (HTML + JavaScript, sin dependencias). |
| `app.py` | Envoltura de Streamlit que muestra `index.html` a pantalla completa. |
| `requirements.txt` | Dependencias de Python para Streamlit. |
| `.streamlit/config.toml` | Tema rosa de Streamlit. |
