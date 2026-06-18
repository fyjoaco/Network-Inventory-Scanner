import csv

OUI_DATABASE = {}

def cargar_ouis():

    try:

        with open(
            "oui.csv",
            encoding="utf-8"
        ) as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:

                prefijo = fila["Assignment"].upper()

                fabricante = fila["Organization Name"]

                OUI_DATABASE[prefijo] = fabricante

        print(
            f"{len(OUI_DATABASE)} fabricantes cargados."
        )

    except Exception as e:

        print(
            "Error cargando OUI:",
            e
        )

cargar_ouis()

import customtkinter as ctk
from tkinter import ttk, filedialog, messagebox
import socket
import subprocess
import threading
import requests
import csv
import re

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

dispositivos = []


def obtener_red_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
    finally:
        s.close()

    return ".".join(ip.split(".")[:3])


def fabricante_por_mac(mac):

    mac = mac.upper()

    mac = mac.replace(
        "-",
        ""
    ).replace(
        ":",
        ""
    )

    prefijo = mac[:6]

    return OUI_DATABASE.get(
        prefijo,
        "Desconocido"
    )


def ping_host(ip):

    subprocess.run(
        ["ping", "-n", "1", "-w", "200", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )


def obtener_arp():

    try:

        salida = subprocess.check_output(
            "arp -a",
            text=True,
            encoding="cp850"
        )

    except:

        salida = subprocess.check_output(
            "arp -a",
            text=True
        )

    patron = r"(\d+\.\d+\.\d+\.\d+)\s+([a-fA-F0-9\-]+)"

    return re.findall(
        patron,
        salida
    )


def escanear_red():

    global dispositivos

    dispositivos.clear()

    tree.delete(*tree.get_children())

    boton_scan.configure(
        state="disabled"
    )

    progreso.set(0)

    red = obtener_red_local()

    total = 254

    hilos = []

    estado_label.configure(
        text="Escaneando..."
    )

    for i in range(1, 255):

        ip = f"{red}.{i}"

        hilo = threading.Thread(
            target=ping_host,
            args=(ip,)
        )

        hilo.start()

        hilos.append(hilo)

        progreso.set(i / total)

        app.update()

    for h in hilos:
        h.join()

    resultados = obtener_arp()

    encontrados = len(resultados)

    for indice, (ip, mac) in enumerate(resultados):

        fabricante = fabricante_por_mac(mac)

        datos = (
            ip,
            mac,
            fabricante,
            "Activo"
        )

        dispositivos.append(datos)

        tree.insert(
            "",
            "end",
            values=datos
        )

        contador_label.configure(
            text=f"Dispositivos: {indice + 1}"
        )

        app.update()

    boton_scan.configure(
        state="normal"
    )

    estado_label.configure(
        text="Escaneo finalizado"
    )

    messagebox.showinfo(
        "Finalizado",
        f"Se encontraron {encontrados} dispositivos."
    )


def iniciar_escaneo():

    threading.Thread(
        target=escanear_red,
        daemon=True
    ).start()


def exportar_csv():

    if not dispositivos:

        messagebox.showwarning(
            "Sin datos",
            "No hay resultados para exportar."
        )

        return

    archivo = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[
            ("CSV", "*.csv")
        ]
    )

    if not archivo:
        return

    with open(
        archivo,
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        writer.writerow(
            [
                "IP",
                "MAC",
                "FABRICANTE",
                "ESTADO"
            ]
        )

        writer.writerows(
            dispositivos
        )

    messagebox.showinfo(
        "Exportado",
        "Archivo CSV guardado correctamente."
    )


# ---------------- GUI ----------------

app = ctk.CTk()

app.geometry("1100x700")

app.title(
    "Network Inventory Scanner"
)

titulo = ctk.CTkLabel(
    app,
    text="NETWORK INVENTORY SCANNER",
    font=(
        "Segoe UI",
        28,
        "bold"
    )
)

titulo.pack(
    pady=20
)

frame_botones = ctk.CTkFrame(
    app
)

frame_botones.pack(
    fill="x",
    padx=20
)

boton_scan = ctk.CTkButton(
    frame_botones,
    text="Escanear Red",
    command=iniciar_escaneo,
    width=180
)

boton_scan.pack(
    side="left",
    padx=10,
    pady=10
)

boton_exportar = ctk.CTkButton(
    frame_botones,
    text="Exportar CSV",
    command=exportar_csv,
    width=180
)

boton_exportar.pack(
    side="left",
    padx=10,
    pady=10
)

contador_label = ctk.CTkLabel(
    frame_botones,
    text="Dispositivos: 0"
)

contador_label.pack(
    side="left",
    padx=20
)

estado_label = ctk.CTkLabel(
    frame_botones,
    text="Esperando..."
)

estado_label.pack(
    side="left",
    padx=20
)

progreso = ctk.CTkProgressBar(
    app,
    width=1000
)

progreso.pack(
    pady=15
)

progreso.set(0)

frame_tabla = ctk.CTkFrame(
    app
)

frame_tabla.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

columnas = (
    "IP",
    "MAC",
    "FABRICANTE",
    "ESTADO"
)

tree = ttk.Treeview(
    frame_tabla,
    columns=columnas,
    show="headings"
)

for col in columnas:

    tree.heading(
        col,
        text=col
    )

    tree.column(
        col,
        width=250,
        anchor="center"
    )

scroll = ttk.Scrollbar(
    frame_tabla,
    orient="vertical",
    command=tree.yview
)

tree.configure(
    yscrollcommand=scroll.set
)

scroll.pack(
    side="right",
    fill="y"
)

tree.pack(
    fill="both",
    expand=True
)

app.mainloop()