import customtkinter as ctk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import messagebox
import os

# --- Configuración Visual ---
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class DashboardApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Data Insights: Empleabilidad Tech")
        self.geometry("850x650")
        self.minsize(700, 500)

        # Variable para almacenar nuestros datos
        self.df = None 
        
        # 1. Cargar los datos desde el archivo real
        self.cargar_datos()

        # 2. Construir la Interfaz
        if self.df is not None:
            self.crear_interfaz()

    def cargar_datos(self):
        try:
            base_dir = os.path.dirname(os.path.abspath(__file__))
            ruta_csv = os.path.join(base_dir, "datos_empleo.csv")
            self.df = pd.read_csv(ruta_csv)
        except FileNotFoundError:
            messagebox.showerror("Error Crítico", "No se encontró el archivo 'datos_empleo.csv'. Asegúrate de crearlo en la misma carpeta.")
            self.destroy() 

    def crear_interfaz(self):
        # --- Panel Superior (KPIs) ---
        frame_superior = ctk.CTkFrame(self, fg_color="transparent")
        frame_superior.pack(pady=20, padx=20, fill="x")

        lbl_titulo = ctk.CTkLabel(frame_superior, text="Mercado Laboral Junior", font=("Segoe UI", 24, "bold"))
        lbl_titulo.pack(side="left")

        # Calculamos el total leyendo la columna exacta de tu CSV
        self.lbl_kpi = ctk.CTkLabel(frame_superior, text="", font=("Segoe UI", 16, "bold"), text_color="#2ecc71")
        self.lbl_kpi.pack(side="right", padx=20)

        # --- Panel Central (Gráfico) ---
        self.frame_grafico = ctk.CTkFrame(self, corner_radius=15, fg_color="#1e1e1e")
        self.frame_grafico.pack(pady=10, padx=20, fill="both", expand=True)

        self.dibujar_grafico()

        # --- Panel Inferior (Controles) ---
        frame_inferior = ctk.CTkFrame(self, fg_color="transparent")
        frame_inferior.pack(pady=20, fill="x")

        btn_actualizar = ctk.CTkButton(frame_inferior, text="Recargar CSV en Vivo", font=("Segoe UI", 14, "bold"), command=self.recargar_datos_reales, fg_color="#8e44ad", hover_color="#9b59b6")
        btn_actualizar.pack()

    def dibujar_grafico(self):
        total_ofertas = self.df["Ofertas_Junior"].sum()
        self.lbl_kpi.configure(text=f"Total Ofertas (CSV): {total_ofertas}")

        for widget in self.frame_grafico.winfo_children():
            widget.destroy()

        figura = plt.Figure(figsize=(8, 4), dpi=100)
        figura.patch.set_facecolor('#1e1e1e') 

        eje = figura.add_subplot(111)
        eje.set_facecolor('#1e1e1e') 
        
        eje.spines['bottom'].set_color('white')
        eje.spines['top'].set_color('white') 
        eje.spines['right'].set_color('white')
        eje.spines['left'].set_color('white')
        eje.tick_params(axis='x', colors='white', labelsize=8)
        eje.tick_params(axis='y', colors='white')

        sectores = self.df["Sector"]
        ofertas = self.df["Ofertas_Junior"]
        
        eje.bar(sectores, ofertas, color='#3498db', width=0.5)
        
        eje.set_title("Ofertas de Empleo por Sector (Datos Reales)", color='white', fontsize=14, pad=15)
        eje.set_ylabel("Cantidad de Vacantes", color='white')

        canvas = FigureCanvasTkAgg(figura, master=self.frame_grafico)
        canvas.draw()
        
        widget_canvas = canvas.get_tk_widget()
        widget_canvas.pack(fill="both", expand=True, padx=10, pady=10)

    def recargar_datos_reales(self):
        # 1. Volvemos a leer el archivo del disco duro
        self.cargar_datos()
        
        # 2. Redibujamos la pantalla con la nueva información
        if self.df is not None:
            self.dibujar_grafico()

# --- Arranque del Programa ---
if __name__ == "__main__":
    app = DashboardApp()
    app.mainloop()
