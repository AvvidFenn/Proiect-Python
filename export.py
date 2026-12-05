import pandas as pd
from datetime import datetime
from tkinter import filedialog, messagebox

def exporta_date(istoric, fprmta_fisier="csv"):
    if not istoric:
        messagebox.showwarning("Nu exista date colectate pentru export")
        return
    
    timestamp_curent = datetime.now().strftime("%Y%m%d_%H%M%S")
    nume_implicit = f"system_log_{timestamp_curent}.{format_fisier}"
    
    if format_fisier == "csv":
        tipuri_fisiere = [("Fișiere CSV", "*.csv")]
        extensie = ".csv"
    elif format_fisier == "xlsx":
        tipuri_fisiere = [("Fișiere Excel", "*.xlsx")]
        extensie = ".xlsx"

    salvare = filedialog.asksaveasfilename (defaultextension=extensie, filetypes=tipuri_fisiere, initialfile=nume_implicit, title="Salvează monitorizarea sistemului",)

    
