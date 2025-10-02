import tkinter as tk
from tkinter import ttk, messagebox
from utils import get_products_by_cluster

class ProductExplorerScreen(tk.Frame):
    def __init__(self, parent, controller, data):
        super().__init__(parent, bg='#f0f0f0')
        self.controller = controller
        self.data = data
        self.build_ui()
    def build_ui(self):
        title = tk.Label(self, text='🔍 Product Explorer', font=('Arial Rounded MT Bold', 22), bg='#f0f0f0', fg='#22223b')
        title.pack(pady=(20, 10))
        # Cluster selector
        selector_frame = tk.Frame(self, bg='#f0f0f0')
        selector_frame.pack(pady=5)
        tk.Label(selector_frame, text='Select Cluster:', font=('Arial', 12), bg='#f0f0f0').pack(side='left', padx=5)
        self.combo = ttk.Combobox(selector_frame, values=sorted(self.data['Cluster'].unique()), state='readonly')
        self.combo.pack(side='left', padx=5)
        self.combo.bind('<<ComboboxSelected>>', lambda e: self.update_table())
        # Search bar
        tk.Label(selector_frame, text='Search:', font=('Arial', 12), bg='#f0f0f0').pack(side='left', padx=5)
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(selector_frame, textvariable=self.search_var)
        search_entry.pack(side='left', padx=5)
        search_entry.bind('<KeyRelease>', lambda e: self.update_table())
        # Product table
        self.tree = ttk.Treeview(self, columns=['Name', 'Price', 'Category'], show='headings')
        for col in ['Name', 'Price', 'Category']:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_by(c, False))
            self.tree.column(col, width=200 if col=='Name' else 100)
        self.tree.pack(pady=10, padx=10, fill='both', expand=True)
        # Navigation
        nav = tk.Frame(self, bg='#f0f0f0')
        nav.pack(pady=10)
        ttk.Button(nav, text='🏠 Dashboard', command=lambda: self.controller.show_screen('DashboardScreen')).pack(side='left', padx=10)
        ttk.Button(nav, text='ℹ️ About', command=lambda: self.controller.show_screen('AboutScreen')).pack(side='left', padx=10)
        self.update_table()
    def update_table(self):
        cluster_id = self.combo.get()
        search = self.search_var.get().lower()
        self.tree.delete(*self.tree.get_children())
        if not cluster_id:
            return
        products = get_products_by_cluster(self.data, int(cluster_id))
        for _, row in products.iterrows():
            name = str(row['Name'])
            if search in name.lower():
                self.tree.insert('', tk.END, values=[name, row['Price'], row.get('Category', '')])
    def sort_by(self, col, descending):
        data = [(self.tree.set(child, col), child) for child in self.tree.get_children('')]
        data.sort(reverse=descending)
        for idx, item in enumerate(data):
            self.tree.move(item[1], '', idx)
        self.tree.heading(col, command=lambda: self.sort_by(col, not descending)) 