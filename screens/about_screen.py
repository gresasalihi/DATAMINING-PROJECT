import tkinter as tk
from tkinter import ttk

class AboutScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='#f0f0f0')
        self.controller = controller
        self.build_ui()
    def build_ui(self):
        title = tk.Label(self, text='ℹ️ About This Project', font=('Arial Rounded MT Bold', 22), bg='#f0f0f0', fg='#22223b')
        title.pack(pady=(30, 10))
        desc = ("This interactive app demonstrates smart device clustering for students, "
                "using real product data and advanced machine learning techniques.\n\n"
                "Features:\n"
                "• Cluster analysis and summary\n"
                "• Interactive visualizations\n"
                "• Product explorer with search and filter\n"
                "• Modern, user-friendly interface\n\n"
                "Developed by: Gresa Salihi\n"
                "Academic Year: 2025\n")
        tk.Label(self, text=desc, font=('Arial', 13), bg='#f0f0f0', fg='#4a4e69', justify='left').pack(pady=10, padx=30, anchor='w')
        nav = tk.Frame(self, bg='#f0f0f0')
        nav.pack(pady=20)
        ttk.Button(nav, text='🏠 Dashboard', command=lambda: self.controller.show_screen('DashboardScreen')).pack(side='left', padx=10)
        ttk.Button(nav, text='🔍 Product Explorer', command=lambda: self.controller.show_screen('ProductExplorerScreen')).pack(side='left', padx=10) 