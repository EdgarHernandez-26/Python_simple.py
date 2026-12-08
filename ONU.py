import pandas as pd
import xml.etree.ElementTree as et
import tkinter as tk
from datetime import datetime


leer = et.parse(r"C:\Users\Edgar Hernández\Downloads\consolidatedLegacyByNAME.xml")

data = leer.getroot()

#lista donde se guardarán los datos
datos = []

#recorrer cada individuo en el archivo
for individuo in data.findall(".//INDIVIDUAL"):
    nombre_completo = " ".join(filter(None,[
        individuo.findtext('FIRST_NAME','').strip(),
        individuo.findtext('SECOND_NAME','').strip(),
        individuo.findtext('THIRD_NAME','').strip(),
        individuo.findtext('FOURTH_NAME','').strip()
    ]))
    #Convertirlo a fecha sin hora
    fecha_inclusion = pd.to_datetime(individuo.findtext('LISTED_ON',''),errors='coerce')

    if pd.notna(fecha_inclusion):
        fecha_inclusion = fecha_inclusion.date()
    else:
        fecha_inclusion = None
    
    #Extraer la ultima fecha de actualizacion
    ultima_fecha = individuo.find('LAST_DAY_UPDATED')
    listas_fecha = []
    if ultima_fecha is not None:
        for value in ultima_fecha.findall('VALUE'):
            fecha_texto = value.text
            if fecha_texto:
                fecha = pd.to_datetime(fecha_texto, errors='coerce')
                if pd.notna(fecha):
                    listas_fecha.append(fecha)
    if listas_fecha:
        ultima = max(listas_fecha).date()
    else:
        ultima = None
    
    datos.append({
        'Tipo': 'INDIVIDUAL',
        'Data ID': int(individuo.findtext('DATAID', '')),
        'Nombre': nombre_completo,
        'Lista': individuo.findtext('UN_LIST_TYPE', ''),
        'Referencia': individuo.findtext('REFERENCE_NUMBER', ''),
        'Fecha Inclusión' : fecha_inclusion,
        'Ultima fecha actualización' : ultima,
        'Designación': individuo.findtext('DESIGNATION/VALUE', ''),
        'Comentario': individuo.findtext('COMMENTS1', ''),
        'Nacionalidad' : individuo.findtext('NATIONALITY/VALUE', '',)
    })

for entidad in data.findall('.//ENTITY'):
    nombre = entidad.findtext('FIRST_NAME','').strip()
    
    #Convertirlo a fecha sin hora
    fecha_inclusion = pd.to_datetime(entidad.findtext('LISTED_ON', ''),errors='coerce')
    if pd.notna(fecha_inclusion):
        fecha_inclusion = fecha_inclusion.date()
    else:
        fecha_inclusion = None
    
    #extraer la ultima fecha de actualización
    ultima_fecha = entidad.find('LAST_DAY_UPDATED')
    listas_fecha = []
    if ultima_fecha is not None:
        for value in ultima_fecha.findall('VALUE'):
            fecha_texto = value.text
            if fecha_texto:
                fecha = pd.to_datetime(fecha_texto,errors='coerce')
                if pd.notna(fecha):
                    listas_fecha.append(fecha)

    if listas_fecha:
        ultima = max(listas_fecha).date()
    else:
        ultima = None
        
    datos.append({
        'Tipo': 'ENTITY',
        'Data ID': int(entidad.findtext('DATAID', '')),
        'Nombre': nombre,
        'Lista': entidad.findtext('UN_LIST_TYPE', ''),
        'Referencia': entidad.findtext('REFERENCE_NUMBER', ''),
        'Fecha Inclusión' : fecha_inclusion,
        'Ultima fecha actualización' :ultima,
        'Designación': entidad.findtext('DESIGNATION', ''),
        'Comentario': entidad.findtext('COMMENTS1', ''),
        'Nacionalidad' : entidad.findtext('COUNTRY', '')
    })

#Crear data frame
df = pd.DataFrame(datos)

# exportar a excel
fecha_hoy = datetime.now().strftime('%d-%m-%Y_%H-%M-%S')
with pd.ExcelWriter(f'Lista Onu {fecha_hoy}.xlsx', engine='openpyxl') as writer:
    df.index = df.index + 1
    df.to_excel(writer, sheet_name=f'Lista_ONU_{fecha_hoy}', index_label='No.')
    ventana = tk.Tk()
    ventana.geometry("300x100")
    ventana.title("creado")
    tk.Label(ventana,
            text="Excel generado correctamente",
            font="Arial, 15",
            fg="Blue").pack(pady=20)
    ventana.mainloop()
    

    

    


