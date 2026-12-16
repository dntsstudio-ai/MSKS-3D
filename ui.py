import tkinter as tk
from tkinter import ttk, messagebox
import threading
import os
from activator import Activator
from config import VERSIONS, LANGUAGES, THEMES

class KeyActivatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title(LANGUAGES["ru"]["title"])
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        
        self.activator = Activator(self.update_log)
        self.lang = "ru"
        self.theme = "dark"
        
        self.setup_ui()
        self.apply_theme()
    
    def setup_ui(self):
        # Верхняя панель (Тема + Язык)
        top_frame = tk.Frame(self.root, height=40)
        top_frame.pack(fill="x", padx=10, pady=5)
        
        tk.Label(top_frame, text="Theme:", fg="white", bg="#2b2b2b", font=("Arial", 10)).pack(side="left")
        self.theme_var = tk.StringVar(value="dark")
        self.theme_combo = ttk.Combobox(top_frame, textvariable=self.theme_var, values=["light", "dark"], state="readonly", width=10)
        self.theme_combo.pack(side="left", padx=5)
        self.theme_combo.bind("<<ComboboxSelected>>", self.on_theme_change)
        
        tk.Label(top_frame, text="Language:", fg="white", bg="#2b2b2b", font=("Arial", 10)).pack(side="left", padx=(20, 0))
        self.lang_var = tk.StringVar(value="ru")
        self.lang_combo = ttk.Combobox(top_frame, textvariable=self.lang_var, values=["ru", "en"], state="readonly", width=10)
        self.lang_combo.pack(side="left", padx=5)
        self.lang_combo.bind("<<ComboboxSelected>>", self.on_lang_change)
        
        # Основной интерфейс
        self.header = tk.LabelFrame(self.root, text="", font=("Arial", 14, "bold"))
        self.header.pack(fill="x", padx=10, pady=10)
        
        self.frame_1 = tk.Frame(self.header)
        self.frame_1.pack(fill="x", pady=5)
        
        self.label_software = tk.Label(self.frame_1, text="", width=15, anchor="w")
        self.label_software.pack(side="left")
        self.software_var = tk.StringVar(value="mastercam")
        self.software_combo = ttk.Combobox(self.frame_1, textvariable=self.software_var, 
                                           values=["mastercam", "compass"], state="readonly", width=20)
        self.software_combo.pack(side="left", padx=5)
        self.software_combo.bind("<<ComboboxSelected>>", self.on_software_change)
        
        self.frame_2 = tk.Frame(self.header)
        self.frame_2.pack(fill="x", pady=5)
        
        self.label_version = tk.Label(self.frame_2, text="", width=15, anchor="w")
        self.label_version.pack(side="left")
        self.version_var = tk.StringVar(value="2026")
        self.version_combo = ttk.Combobox(self.frame_2, textvariable=self.version_var, 
                                          values=VERSIONS["mastercam"], state="readonly", width=20)
        self.version_combo.pack(side="left", padx=5)
        
        self.frame_3 = tk.Frame(self.header)
        self.frame_3.pack(fill="x", pady=5)
        
        self.label_path = tk.Label(self.frame_3, text="", width=15, anchor="w")
        self.label_path.pack(side="left")
        self.path_entry = tk.Entry(self.frame_3, width=50)
        self.path_entry.pack(side="left", padx=5)
        
        self.label_example = tk.Label(self.frame_3, text="", fg="gray", font=("Arial", 8))
        self.label_example.pack(side="left", padx=5)
        
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=10)
        
        self.btn_start = tk.Button(self.btn_frame, text="", command=self.start_activation, 
                                   width=30, font=("Arial", 11, "bold"), cursor="hand2")
        self.btn_start.pack()
        
        self.progress_frame = tk.Frame(self.root)
        self.progress_frame.pack(fill="x", padx=10, pady=5)
        
        self.progress_bar = ttk.Progressbar(self.progress_frame, mode='determinate', length=450)
        self.progress_bar.pack(fill="x")
        
        self.log_frame = tk.LabelFrame(self.root, text="", font=("Arial", 10))
        self.log_frame.pack(fill="x", padx=10, pady=5)
        
        self.log_label = tk.Label(self.log_frame, text="", fg="gray", font=("Consolas", 9))
        self.log_label.pack(pady=5)
        
        self.key_frame = tk.LabelFrame(self.root, text="", font=("Arial", 10))
        self.key_frame.pack(fill="x", padx=10, pady=5)
        
        self.key_label = tk.Label(self.key_frame, text="", fg="blue", font=("Consolas", 10))
        self.key_label.pack(pady=5)
        
        self.path_info_frame = tk.LabelFrame(self.root, text="", font=("Arial", 10))
        self.path_info_frame.pack(fill="x", padx=10, pady=5)
        
        self.license_path_label = tk.Label(self.path_info_frame, text="", fg="green", font=("Consolas", 8), wraplength=550)
        self.license_path_label.pack(pady=5)
    
    def apply_theme(self):
        theme = THEMES[self.theme]
        self.root.configure(bg=theme["bg"])
        self.header.configure(bg=theme["bg"], fg=theme["fg"])
        self.btn_start.configure(bg=theme["btn_bg"], fg=theme["btn_fg"])
        self.label_example.configure(fg=theme["label_fg"])
        self.log_label.configure(fg=theme["label_fg"])
        
        # Обновление текстов
        self.update_texts()
    
    def update_texts(self):
        lang = LANGUAGES[self.lang]
        self.root.title(lang["title"])
        self.label_software.config(text=lang["software_label"])
        self.label_version.config(text=lang["version_label"])
        self.label_path.config(text=lang["path_label"])
        self.label_example.config(text=lang["path_example"])
        self.btn_start.config(text=lang["start_btn"])
        self.log_frame.config(text=lang["status_label"])
        self.key_frame.config(text=lang["key_label"])
        self.path_info_frame.config(text=lang["license_path_label"])
        self.log_label.config(text=lang["ready"])
    
    def on_theme_change(self, event):
        self.theme = self.theme_var.get()
        self.apply_theme()
    
    def on_lang_change(self, event):
        self.lang = self.lang_var.get()
        self.update_texts()
    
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
        self.log_label.config(text=LANGUAGES[self.lang]["init"])
        self.key_label.config(text="")
        self.license_path_label.config(text="")
        
        # Анимация кнопки
        self.animate_button()
        
        custom_path = self.path_entry.get().strip() if self.path_entry.get().strip() else None
        
        thread = threading.Thread(target=self.run_activation, args=(custom_path,))
        thread.daemon = True
        thread.start()
    
    def animate_button(self):
        # Простая анимация пульсации
        pass
    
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
            resp = messagebox.askyesno(LANGUAGES[self.lang]["error_title"], LANGUAGES[self.lang]["file_busy"], icon='warning')
            if resp:
                os.system("shutdown /r /t 10")
        elif success:
            messagebox.showinfo(LANGUAGES[self.lang]["success_title"], LANGUAGES[self.lang]["success_msg"].format(key=key, path=license_path))
        else:
            messagebox.showwarning(LANGUAGES[self.lang]["error_title"], msg)
