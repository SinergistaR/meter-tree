# meter_tree/app.py
import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os

def load_dataframe(path: str) -> pd.DataFrame:
    if path.lower().endswith(".csv"):
        return pd.read_csv(path)
    elif path.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    else:
        raise ValueError("Formato non supportato. Usa .csv, .xlsx o .xls")

def main():
    root = tk.Tk()
    root.withdraw()  # niente finestra principale

    path = filedialog.askopenfilename(
        title="Seleziona file CSV o Excel",
        filetypes=[("CSV", "*.csv"), ("Excel", "*.xlsx *.xls"), ("Tutti i file", "*.*")]
    )
    if not path:
        return  # annullato

    try:
        df = load_dataframe(path)
        info = f"File: {os.path.basename(path)}\nRighe x Colonne: {df.shape[0]} x {df.shape[1]}"
        messagebox.showinfo("Caricamento riuscito", info)
    except Exception as e:
        messagebox.showerror("Errore", str(e))

if __name__ == "__main__":
    main()

