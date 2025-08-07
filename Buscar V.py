# -*- coding: utf-8 -*-
"""
Created on Mon Aug  4 10:52:29 2025

@author: JorgeIsraelAcevedoBe
"""

import pandas as pd
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

# Ocultar la ventana principal de Tkinter
Tk().withdraw()

# Seleccionar el archivo CSV
archivo_csv = askopenfilename(
    title="Selecciona el archivo CSV",
    filetypes=[("Archivos CSV", "*.csv")]
)

# Seleccionar el archivo Excel
archivo_excel = askopenfilename(
    title="Selecciona el archivo Excel",
    filetypes=[("Archivos Excel", "*.xlsx *.xls")]
)

# Leer los archivos
df_csv = pd.read_csv(archivo_csv, dtype=str, encoding='latin1') 
df_excel = pd.read_excel(archivo_excel, dtype=str)

# Limpiar espacios por si acaso
df_csv['Cuenta / Clabe / Celular'] = df_csv['Cuenta / Clabe / Celular'].str.strip()
df_excel['CUENTA / CLABE INTERBANCARIA'] = df_excel['CUENTA / CLABE INTERBANCARIA'].str.strip()

# Crear un diccionario de mapeo: Cuenta -> ID
mapa_id = dict(zip(df_csv['Cuenta / Clabe / Celular'], df_csv['ID']))

# Reemplazar en Excel donde ID BANCO == "NUEVO"
mascara = df_excel['ID BANCO'] == 'NUEVO'
df_excel.loc[mascara, 'ID BANCO'] = df_excel.loc[mascara, 'CUENTA / CLABE INTERBANCARIA'].map(mapa_id)

# Guardar el archivo actualizado
nombre_archivo = os.path.splitext(os.path.basename(archivo_excel))[0]
archivo_salida = f"{nombre_archivo}_actualizado.xlsx"
df_excel.to_excel(archivo_salida, index=False)

print(f"Archivo actualizado guardado como: {archivo_salida}")
