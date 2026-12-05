import pandas as pd
from datetime import datetime
from tkinter import filedialog, messagebox

def exporta_date(istoric, format_fisier="csv"):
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

    path_salvare = filedialog.asksaveasfilename (defaultextension=extensie, filetypes=tipuri_fisiere, initialfile=nume_implicit, title="Salvează monitorizarea sistemului",)

    if not path_salvare:
        return

    try:
        df = pd.DataFrame(istoric)

        if format_fisier == "csv":
            df.to_csv(path_salvare, index=False, encoding="utf-8-sig")
        elif format_fisier == "xlsx":
            df.to_excel(path_salvare, index=False, engine="openpyxl")

        messagebox.showinfo("Export reușit", f"Datele au fost salvate cu succes în:\n{path_salvare}")

    except Exception as e:
        messagebox.showerror("Eroare la export", f"Nu s-a putut salva fișierul:\n{e}")
