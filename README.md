# Network Inventory Scanner

🇪🇸 Español | 🇺🇸 English

---

# 🇪🇸 Español

## Descripción

Network Inventory Scanner es una aplicación de escritorio desarrollada en Python para descubrir e inventariar dispositivos conectados a una red local.

La herramienta realiza un escaneo automático de la red, identifica dispositivos activos, obtiene sus direcciones IP y MAC, y determina el fabricante utilizando la base de datos oficial IEEE OUI.

## Características

* Descubrimiento automático de dispositivos en la red local.
* Detección de direcciones IP.
* Detección de direcciones MAC.
* Identificación de fabricantes mediante la base IEEE OUI.
* Interfaz gráfica moderna con tema oscuro.
* Exportación de resultados a CSV.
* Escaneo concurrente mediante multithreading.
* Funciona sin depender de APIs externas.

## Tecnologías Utilizadas

* Python
* CustomTkinter
* Multithreading
* Networking
* CSV Processing
* IEEE OUI Database

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/fyjoaco/network-inventory-scanner.git
cd network-inventory-scanner
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar:

```bash
python network_inventory_scanner.py
```

## Estructura del Proyecto

```text
network_inventory_scanner.py
oui.csv
requirements.txt
README.md
```

## Casos de Uso

* Inventario de dispositivos de red.
* Auditorías básicas de redes.
* Identificación de equipos conectados.
* Aprendizaje de redes y Python.
* Proyecto de portfolio para soporte IT y desarrollo.

## Mejoras Futuras

* Escaneo de puertos.
* Detección de nombre de host.
* Detección de sistema operativo.
* Base de datos SQLite.
* Generación de reportes PDF.
* Visualización de topología de red.

---

# 🇺🇸 English

## Description

Network Inventory Scanner is a Python desktop application designed to discover and inventory devices connected to a local network.

The application automatically scans the network, identifies active devices, retrieves IP and MAC addresses, and determines device manufacturers using the official IEEE OUI database.

## Features

* Automatic local network discovery.
* IP address detection.
* MAC address detection.
* Manufacturer identification using the IEEE OUI database.
* Modern dark-themed graphical interface.
* CSV export functionality.
* Multithreaded scanning.
* Works without external APIs.

## Technologies Used

* Python
* CustomTkinter
* Multithreading
* Networking
* CSV Processing
* IEEE OUI Database

## Installation

Clone the repository:

```bash
git clone https://github.com/fyjoaco/network-inventory-scanner.git
cd network-inventory-scanner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python network_inventory_scanner.py
```

## Project Structure

```text
network_inventory_scanner.py
oui.csv
requirements.txt
README.md
```

## Use Cases

* Network device inventory.
* Basic network auditing.
* Connected device identification.
* Networking and Python learning.
* Portfolio project for IT Support and Junior Developers.

## Future Improvements

* Port scanning.
* Hostname detection.
* Operating system fingerprinting.
* SQLite integration.
* PDF report generation.
* Network topology visualization.

## License

MIT License

---

## Author

**Joaco (fyjoaco)**

Python Developer | IT Support | Networking Enthusiast

GitHub: https://github.com/fyjoaco
