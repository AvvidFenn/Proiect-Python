import customtkinter as ctk
from collections import deque
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import MaxNLocator

from monitor import citeste_parametrii
from export import exporta_date

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PlottareSistemAPP(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Monitor Sistem Live")
        self.geometry("1020x640")
        self.minsize(920, 540)

        self.max_points = 60
        self.timestamps = deque(maxlen=self.max_points)
        self.cpu_data = deque(maxlen=self.max_points)
        self.ram_data = deque(maxlen=self.max_points)
        self.full_history = []
        self.is_paused = False
        
        self._ui()
        self._plottare()
        self._actualizare_date()
        
    def _ui(self):
        rama_sus = ctk.CTkFrame(self)
        rama_sus.pack(fill="x", padx=15, pady=(15,5))
        self.cpu_Label = ctk.CTkLabel(rama_sus, text="CPU = 0%", width=125, anchor="w", font=ctk.CTkFont(size=18, weight="bold"))
        self.cpu_Label.pack(side="left", padx=20, pady=10)

        self.ram_Label = ctk.CTkLabel(rama_sus, text="RAM = 0%", width=125, anchor="w", font=ctk.CTkFont(size=18, weight="bold"))
        self.ram_Label.pack(side="left", padx=20, pady=10)

        self.disk_Label = ctk.CTkLabel(rama_sus, text="Disk = 0% (0 GB liberi)", width=125, anchor="w", font=ctk.CTkFont(size=16, weight="bold"))
        self.disk_Label.pack(side="left", padx=20, pady=10)

        self.disk_bar = ctk.CTkProgressBar(rama_sus, width=140, height=14)
        self.disk_bar.set(0)
        self.disk_bar.pack(side="left", padx=(0, 20), pady=10)

        self.status_Label = ctk.CTkLabel(rama_sus,text="Status: Normal",text_color="#2ecc71",font=ctk.CTkFont(size=14, weight="bold"),)
        self.status_Label.pack(side="right", padx=15, pady=10)
        
        self.rama_plot = ctk.CTkFrame(self)
        self.rama_plot.pack(fill="both", expand=True, padx=15, pady=10)
        self.rama_plot.pack_propagate(False)

        rama_jos = ctk.CTkFrame(self)
        rama_jos.pack(fill="x", padx=15, pady=(5,15))

        self.buton_pauza = ctk.CTkButton(rama_jos, text="Pause", command=self._toggle_pause, width=110)
        self.buton_pauza.pack(side="left", padx=15, pady=10)

        self.buton_csv = ctk.CTkButton(rama_jos,text="Export CSV",command=lambda: exporta_date(self.full_history, "csv"),width=110,fg_color="#36b8c2",hover_color="#1d5e63",)
        self.buton_csv.pack(side="left", padx=5, pady=10)

        self.buton_xlsx = ctk.CTkButton(rama_jos,text="Export Excel",command=lambda: exporta_date(self.full_history, "xlsx"),width=110,fg_color="#a761e8",hover_color="#673c8f",)
        self.buton_xlsx.pack(side="left", padx=5, pady=10)

    def _plottare(self):
        plt.style.use("dark_background")
        self.fig, (self.ax_cpu, self.ax_ram) = plt.subplots(2, 1, figsize=(8, 5), dpi=100)
        self.fig.patch.set_facecolor("#2b2b2b")
        self.fig.subplots_adjust(left=0.07, right=0.97, top=0.92, bottom=0.10, hspace=0.35)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.rama_plot)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def _actualizare_date(self):
        if not self.is_paused:
            date = citeste_parametrii()
            self.timestamps.append(date["timestamp"])
            self.cpu_data.append(date["cpu"])
            self.ram_data.append(date["ram"])
            self.full_history.append(date)

            self.cpu_Label.configure(text=f"CPU = {date['cpu']:.1f}%")
            self.ram_Label.configure(text=f"RAM = {date['ram']:.1f}%")
            self.disk_Label.configure(text=f"Disk = {date['disk_percent']:.1f}% ({date['disk_free_gb']} GB liberi)")
            self.disk_bar.set(date["disk_percent"] / 100.0)

            if date["cpu"] >= 80.0:
                culoare_cpu = "#e32749"
                self.status_Label.configure(text="ALERTĂ: CPU ridicat!", text_color="#e74c3c")
            else:
                culoare_cpu = "#3498db"
                self.status_Label.configure(text="Status: Normal", text_color="#2ecc71")

            self.ax_cpu.clear()
            self.ax_cpu.set_facecolor("#1e1e1e")
            self.ax_cpu.plot(list(self.timestamps), list(self.cpu_data), color=culoare_cpu, linewidth=2)
            self.ax_cpu.set_ylim(0, 100)
            self.ax_cpu.set_title("Utilizare CPU (%)", fontsize=11)
            self.ax_cpu.xaxis.set_major_locator(MaxNLocator(nbins=8))
            self.ax_cpu.tick_params(axis="x", labelsize=8)
            
            self.ax_ram.clear()
            self.ax_ram.set_facecolor("#1e1e1e")
            self.ax_ram.plot(list(self.timestamps), list(self.ram_data), color="#9b59b6", linewidth=2)
            self.ax_ram.set_ylim(0, 100)
            self.ax_ram.set_title("Utilizare Memorie RAM (%)", fontsize=11)
            self.ax_ram.xaxis.set_major_locator(MaxNLocator(nbins=8))
            self.ax_ram.tick_params(axis="x", labelsize=8)

            self.canvas.draw_idle()
            
        self.after(1000, self._actualizare_date)
        
    def _toggle_pause(self):
        self.is_paused = not self.is_paused
        self.buton_pauza.configure(text="Resume" if self.is_paused else "Pause")
