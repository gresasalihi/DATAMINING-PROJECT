# ui_app.py - Interaktiv, mbreslënës, i dizajnuar enkas për prezantimin e projektit

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from utils import load_clustered_data
from screens.splash_screen import SplashScreen
from screens.dashboard_screen import DashboardScreen
from screens.product_explorer_screen import ProductExplorerScreen
from screens.about_screen import AboutScreen
from visualizations.plot_functions import elbow_plot, pca_cluster_plot, price_boxplot_by_cluster, silhouette_score_plot

# Ngarko të dhënat
DATA_PATH = 'data/clustered_newegg_products.csv'
data = load_clustered_data(DATA_PATH)

PLOT_FUNCS = {
    'Elbow Plot': elbow_plot,
    'PCA Cluster Plot': pca_cluster_plot,
    'Price Boxplot': price_boxplot_by_cluster,
    'Silhouette Score': silhouette_score_plot
}

class AppController(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Smart Device Clustering for Students')
        self.geometry('1100x700')
        self.configure(bg='#f0f0f0')
        self.screens = {}
        self.container = tk.Frame(self, bg='#f0f0f0')
        self.container.pack(fill='both', expand=True)
        self.show_screen('SplashScreen')

    def show_screen(self, screen_name):
        for widget in self.container.winfo_children():
            widget.destroy()
        if screen_name == 'SplashScreen':
            screen = SplashScreen(self.container, self)
        elif screen_name == 'DashboardScreen':
            screen = DashboardScreen(self.container, self, data, PLOT_FUNCS)
        elif screen_name == 'ProductExplorerScreen':
            screen = ProductExplorerScreen(self.container, self, data)
        elif screen_name == 'AboutScreen':
            screen = AboutScreen(self.container, self)
        else:
            raise ValueError(f'Unknown screen: {screen_name}')
        screen.pack(fill='both', expand=True)

if __name__ == '__main__':
    app = AppController()
    app.mainloop()
