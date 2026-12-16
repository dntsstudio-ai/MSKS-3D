import tkinter as tk
from tkinter import ttk, messagebox
import threading
import os
from activator import Activator
from config import VERSIONS

class KeyActivatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("KeyActivator Pro")
        self.root.geometry("650x450")
        self.root.resizable(False, False)
        
        self.activator = Activator(self.update_log)
        self.setup_ui()
    
    def setup_ui(self):
        header = tk.LabelFrame(self.root, text="Активация ПО", font=("Arial", 14, "bold"))
        header.pack(fill="x", padx=10, pady=10)
        
        frame_1 = tk.Frame(header)
        frame_1.pack(fill="x", pady=5)
        
        tk.Label(frame_1, text="Программа:", width=15, anchor="w").pack(side="left")
        self.software_var = tk.StringVar(value="mastercam")
        self.software_combo = ttk.Combobox(frame_1, textvariable=self.software_var, 
                                           values=["mastercam", "compass"], state="readonly", width=20)
        self.software_combo.pack(side="left", padx=5)
        self.software_combo.bind("<<ComboboxSelected>>", self.on_software_change)
        
        frame_2 = tk.Frame(header)
        frame_2.pack(fill="x", pady=5)
        
        tk.Label(frame_2, text="Версия:", width=15, anchor="w").pack(side="left")
        self.version_var = tk.StringVar(value="2026")
        self.version_combo = ttk.Combobox(frame_2, textvariable=self.version_var, 
                                          values=VERSIONS["mastercam"], state="readonly", width=20)
        self.version_combo.pack(side="left", padx=5)
        
        frame_3 = tk.Frame(header)
        frame_3.pack(fill="x", pady=5)
        
        tk.Label(frame_3, text="Путь к ПО:", width=15, anchor="w").pack(side="left")
        self.path_entry = tk.Entry(frame_3, width=50)
        self.path_entry.pack(side="left", padx=5)
        
        path_label = tk.Label(frame_3, text="Пример: C:\\Program Files\\CNC Software\\Mastercam 2026", fg="gray", font=("Arial", 8))
        path_label.pack(side="left", padx=5)
        
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        self.btn_start = tk.Button(btn_frame, text="ЗАПУСТИТЬ АКТИВАЦИЮ", command=self.start_activation, 
                                   width=30, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
        self.btn_start.pack()
        
        progress_frame = tk.Frame(self.root)
        progress_frame.pack(fill="x", padx=10, pady=5)
        
        self.progress_bar = ttk.Progressbar(progress_frame, mode='determinate', length=450)
        self.progress_bar.pack(fill="x")
        
        log_frame = tk.LabelFrame(self.root, text="Статус", font=("Arial", 10))
        log_frame.pack(fill="x", padx=10, pady=5)
        
        self.log_label = tk.Label(log_frame, text="Готов к работе", fg="gray", font=("Consolas", 9))
        self.log_label.pack(pady=5)
        
        key_frame = tk.LabelFrame(self.root, text="Лицензионный ключ", font=("Arial", 10))
        key_frame.pack(fill="x", padx=10, pady=5)
        
        self.key_label = tk.Label(key_frame, text="", fg="blue", font=("Consolas", 10))
        self.key_label.pack(pady=5)
        
        path_info_frame = tk.LabelFrame(self.root, text="Путь к файлу лицензии", font=("Arial", 10))
        path_info_frame.pack(fill="x", padx=10, pady=5)
        
        self.license_path_label = tk.Label(path_info_frame, text="", fg="green", font=("Consolas", 8), wraplength=550)
        self.license_path_label.pack(pady=5)
    
    def on_software_change(self, event):
        sw = self.software_var.get()
        self.version_combo['values'] = VERSIONS[sw]
        self.version_var.set(VERSIONS[sw][0])
    
    def update_log(self, text):
        self.root.after(0, lambda: self.log_label.config(text=text))
        self.root.after(0, lambda: self.progress_bar.step(25))
    
    def start_activation(self):
        self.btn_start.config(state="disabled")
        self.progress_bar['value'] = 0
        self.log_label.config(text="Инициализация...")
        self.key_label.config(text="")
        self.license_path_label.config(text="")
        
        custom_path = self.path_entry.get().strip() if self.path_entry.get().strip() else None
        
        thread = threading.Thread(target=self.run_activation, args=(custom_path,))
        thread.daemon = True
        thread.start()
    
    def run_activation(self, custom_path):
        sw = self.software_var.get()
        ver = self.version_var.get()
        
        success, msg, key, license_path = self.activator.activate(sw, ver, custom_path)
        
        self.root.after(0, lambda: self.finish_activation(success, msg, key, license_path))
    
    def finish_activation(self, success, msg, key, license_path):
        self.progress_bar['value'] = 100
        self.btn_start.config(state="normal")
        self.log_label.config(text=msg)
        
        if key:
            self.key_label.config(text=key)
        
        if license_path:
            self.license_path_label.config(text=license_path)
        
        if "Файл занят" in msg:
            resp = messagebox.askyesno("Ошибка", "Файл занят. Перезагрузить компьютер?", icon='warning')
            if resp:
                os.system("shutdown /r /t 10")
        elif success:
            messagebox.showinfo("Успех", f"Активация завершена.\n\nКлюч: {key}\n\nФайл лицензии: {license_path}\n\nПерезапустите программу.")
        else:
            messagebox.showwarning("Ошибка", msg)
