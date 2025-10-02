import tkinter as tk
from tkinter import ttk
import itertools

class SplashScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg='#3a3a6a')
        self.logo = tk.Label(self, text='🤖', font=('Segoe UI Emoji', 80), bg='#3a3a6a', fg='#f2e9e4')
        self.logo.pack(pady=(70, 10))
        self.title = tk.Label(self, text='Smart Device Clustering', font=('Segoe UI Black', 32, 'bold'), bg='#3a3a6a', fg='#f2e9e4')
        self.title.pack(pady=(0, 10))
        self.subtitle = tk.Label(self, text='', font=('Segoe UI', 16), bg='#3a3a6a', fg='#c9ada7')
        self.subtitle.pack(pady=(0, 40))
        self.typewriter("Discover the best devices for your academic journey!")
        self.progress = ttk.Progressbar(self, mode='indeterminate', length=320)
        self.progress.pack(pady=(0, 30))
        self.progress.start(10)
        self.continue_btn = ttk.Button(self, text='✨ Enter Dashboard', command=self.goto_dashboard, style='Accent.TButton')
        self.continue_btn.pack(ipadx=24, ipady=10)
        self.bounce_logo()
    def typewriter(self, text, i=0):
        if i <= len(text):
            self.subtitle.config(text=text[:i])
            self.after(35, lambda: self.typewriter(text, i+1))
    def bounce_logo(self, up=True, count=0):
        if count < 10:
            pady = (70 + (5 if up else -5), 10)
            self.logo.pack_configure(pady=pady)
            self.after(60, lambda: self.bounce_logo(not up, count+1))
        else:
            self.logo.pack_configure(pady=(70, 10))
    def goto_dashboard(self):
        self.progress.stop()
        self.controller.show_screen('DashboardScreen') 