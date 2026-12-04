# Telecom-Transandina

## Descripción del proyecto

Script de automatización desarrollado en Python para la
auditoría y respaldo de configuraciones de nodos regionales
mediante conexiones SSH simuladas con Netmiko.

## Objetivos

- Automatizar el respaldo de configuraciones.
- Controlar errores de conexión mediante try/except.
- Generar registros de auditoría mediante logging.
- Verificar los resultados del procedimiento.

## Nodos regionales simulados

- Antofagasta: conexión exitosa.
- Tocopilla: error de conexión simulado.
- Iquique: conexión exitosa.

## Requisitos

- Python 3.
- Librería Netmiko.

## Instalación y ejecución

Instalar las dependencias:

    pip install -r requirements.txt

Ejecutar el programa:

    python pregunta4s6.py

## Resultados esperados

- Nodos procesados: 3.
- Respaldos exitosos: 2.
- Respaldos fallidos: 1.
- Efectividad: 66,67 %.

## Buenas prácticas de programación y seguridad

- Uso de comentarios y docstrings.
- Control de excepciones.
- Registro de eventos con fecha y hora.
- Control de versiones mediante GitHub.
- Exclusión de archivos sensibles mediante .gitignore.
- Uso de variables de entorno para futuras conexiones reales.

## Consideraciones

Proyecto desarrollado con fines académicos en un entorno
de simulación, sin conexiones a dispositivos reales.
