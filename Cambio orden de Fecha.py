# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 15:10:59 2025

@author: JorgeIsraelAcevedoBe
"""

import pandas as pd
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

# Ocultar ventana principal
Tk().withdraw()

# Seleccionar archivo CSV
archivo_csv = askopenfilename(
    title="Selecciona el archivo CSV",
    filetypes=[("Archivos CSV", "*.csv")]
)

# Leer archivo CSV
df = pd.read_csv(archivo_csv)

# Mostrar contenido y columnas
print("Contenido del archivo:")
print(df)
print("\nTítulos de las columnas:")
print(df.columns) 

# --- CONVERTIR LA COLUMNA 'Date (UTC)' ---
columna_fecha = 'Date (UTC)'

if columna_fecha in df.columns:
    try:
        # Convertir del formato MM-DD-YYYY al estándar YYYY-MM-DD
        df[columna_fecha] = pd.to_datetime(df[columna_fecha], format='%m-%d-%Y', errors='coerce')
        df[columna_fecha] = df[columna_fecha].dt.strftime('%Y-%m-%d')

        print("\nFechas convertidas exitosamente:")
        print(df[columna_fecha])

    except Exception as e:
        print(f"\nError al convertir fechas: {e}")
else:
    print(f"\nLa columna '{columna_fecha}' no se encuentra en el archivo.")

# Guardar archivo modificado automáticamente
nombre_archivo = os.path.splitext(os.path.basename(archivo_csv))[0]
carpeta_destino = os.path.dirname(archivo_csv)
nuevo_archivo = os.path.join(carpeta_destino, f"{nombre_archivo}_modificado.csv")

df.to_csv(nuevo_archivo, index=False)
print(f"\nArchivo modificado guardado como: {nuevo_archivo}")