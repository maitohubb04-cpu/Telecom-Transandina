# -*- coding: utf-8 -*-
"""
Telecom Transandina
Sistema de auditoría y respaldo de configuraciones.

El programa simula conexiones SSH mediante Netmiko,
genera respaldos de configuraciones, controla errores
de conexión y registra los eventos de auditoría.

Nodos regionales:
Antofagasta, Tocopilla e Iquique.
"""


import logging
import os
from datetime import datetime
from netmiko.exceptions import NetmikoTimeoutException

# Directorio de almacenamiento de respaldos
DIRECTORIO = "Respaldos"

os.makedirs(DIRECTORIO, exist_ok=True)

# Inventario de nodos regionales simulados
nodos = {
    "Antofagasta": True,
    "Tocopilla": False,
    "Iquique": True
}

# Configuración del registro de auditoría
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            "registro_auditoria.log", encoding="utf-8"
        ),
        logging.StreamHandler()
    ],
    force=True
)

import netmiko
from unittest.mock import Mock, patch


def conexion_simulada(host, device_type):
    """Representa una sesión Netmiko sin acceder a una red real."""

    if not nodos[host]:
        raise NetmikoTimeoutException("Nodo sin respuesta")

    sesion = Mock()

    sesion.send_command.return_value = (
        f"hostname Nodo-{host}\n"
        "! Configuracion ficticia de laboratorio\n"
        "end\n"
    )

    return sesion


def generar_respaldo(nodo):
    """Consulta una running-config simulada y almacena el respaldo."""

    conexion = None

    try:
        logging.info(f"Iniciando conexion SSH simulada: {nodo}")

        # Establecimiento de conexión simulada
        conexion = netmiko.ConnectHandler(
            host=nodo,
            device_type="cisco_ios"
        )

        # Consulta de la configuración activa
        configuracion = conexion.send_command("show running-config")

        # Nombre del archivo con fecha y hora
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        archivo = os.path.join(DIRECTORIO, f"{nodo}_{fecha}.txt")

        # Almacenamiento del respaldo
        with open(archivo, "w", encoding="utf-8") as respaldo:
            respaldo.write(configuracion)

        logging.info(f"Respaldo exitoso: {archivo}")
        return True

    except NetmikoTimeoutException:
        logging.error(f"{nodo}: Tiempo de espera agotado (simulado)")
        return False

    except OSError as error:
        logging.error(f"{nodo}: Error de almacenamiento: {error}")
        return False

    finally:
        if conexion is not None:
            conexion.disconnect()

# Contadores de resultados
exitosos = 0
fallidos = 0

# Ejecución en modo simulado
with patch("netmiko.ConnectHandler", side_effect=conexion_simulada):

    for nodo in nodos:

        if generar_respaldo(nodo):
            exitosos += 1
        else:
            fallidos += 1

# Resumen de resultados
print("\n===== RESUMEN DE AUDITORIA =====")
print(f"Nodos procesados: {len(nodos)}")
print(f"Respaldos exitosos: {exitosos}")
print(f"Respaldos fallidos: {fallidos}")

# Cálculo de efectividad
print(f"Efectividad: {exitosos / len(nodos) * 100:.2f}%")

# Verificación de archivos generados
print("\nArchivos de respaldo disponibles:")

for archivo in sorted(os.listdir(DIRECTORIO)):
    print(archivo)

logging.info("Proceso de auditoria finalizado")