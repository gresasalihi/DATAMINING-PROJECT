import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd

# Import matplotlib configuration
try:
    from matplotlib_config import tkagg, MATPLOTLIB_AVAILABLE
    FigureCanvasTkAgg = tkagg.FigureCanvasTkAgg if MATPLOTLIB_AVAILABLE else None
except ImportError:
    try:
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        MATPLOTLIB_AVAILABLE = True
    except ImportError:
        FigureCanvasTkAgg = None
        MATPLOTLIB_AVAILABLE = False

from utils import get_cluster_summary

class DashboardScreen(tk.Frame):
    def __init__(self, parent, controller, data, plot_funcs):
        super().__init__(parent, bg='#f0f0f0')
        self.controller = controller
        self.data = data
        self.plot_funcs = plot_funcs
        self.current_plot = None
        
        # Student-friendly cluster labels and descriptions
        self.cluster_labels = {
            0: "🔥 High-end Devices – Powerful but expensive",
            1: "✅ Balanced Picks – Good for most students", 
            2: "💸 Budget-Friendly – Affordable for basic needs",
            3: "🚀 Ultra-Premium – For professional work"
        }
        self.cluster_descriptions = {
            0: "Perfect for students who need maximum performance for programming, gaming, or video editing.",
            1: "Ideal for most students - great balance of price and performance for academic tasks.",
            2: "Best for students on a tight budget who need basic computing for web browsing and documents.",
            3: "For students requiring professional-grade performance for AI/ML, 3D rendering, or research."
        }
        
        self.build_ui()

    def build_ui(self):
        # Main title with purpose
        title_frame = tk.Frame(self, bg='#f0f0f0')
        title_frame.pack(pady=(20, 10))
        
        title = tk.Label(title_frame, text='🎓 Smart Device Recommendations for Students', 
                        font=('Arial Rounded MT Bold', 22), bg='#f0f0f0', fg='#22223b')
        title.pack()
        
        subtitle = tk.Label(title_frame, text='Find the perfect device based on your budget and needs', 
                           font=('Arial', 12), bg='#f0f0f0', fg='#666666')
        subtitle.pack(pady=(5, 0))

        # Interactive buttons frame
        button_frame = tk.Frame(self, bg='#f0f0f0')
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text='🎯 Show Best Student Choice', 
                  command=self.show_best_choice).pack(side='left', padx=5)
        ttk.Button(button_frame, text='🔍 Compare Clusters', 
                  command=self.compare_clusters).pack(side='left', padx=5)
        ttk.Button(button_frame, text='💰 Budget Filter', 
                  command=self.show_budget_filter).pack(side='left', padx=5)
        ttk.Button(button_frame, text='🔍 Product Explorer', 
                  command=lambda: self.controller.show_screen('ProductExplorerScreen')).pack(side='left', padx=5)
        
        # Cluster summary table with user-friendly labels
        summary_frame = tk.Frame(self, bg='#f0f0f0')
        summary_frame.pack(pady=10, padx=20, fill='x')
        
        summary_label = tk.Label(summary_frame, text='📊 Device Categories Analysis', 
                                font=('Arial Rounded MT Bold', 16), bg='#f0f0f0', fg='#22223b')
        summary_label.pack(pady=(0, 10))
        
        summary_df = get_cluster_summary(self.data)
        
        # Create enhanced table with user-friendly labels
        columns = ['Category', 'Product Count', 'Average Price', 'Max Price', 'Most Common Category']
        tree = ttk.Treeview(summary_frame, columns=columns, show='headings', height=5)
        
        for col in columns:
            tree.heading(col, text=col)
            if col == 'Category':
                tree.column(col, width=300)
            elif col == 'Most Common Category':
                tree.column(col, width=200)
            else:
                tree.column(col, width=120)
        
        # Insert data with user-friendly labels
        for _, row in summary_df.iterrows():
            cluster_num = int(row['Cluster'])
            category_label = self.cluster_labels.get(cluster_num, f"Cluster {cluster_num}")
            
            tree.insert('', tk.END, values=[
                category_label,
                row['Product Count'],
                f"${row['Average Price']:.0f}",
                f"${row['Max Price']:.0f}",
                row['Most Common Category']
            ])
        
        tree.pack(fill='x')
        
        # Description area
        self.description_label = tk.Label(summary_frame, text='', 
                                         font=('Arial', 11), bg='#f0f0f0', fg='#444444',
                                         wraplength=800, justify='left')
        self.description_label.pack(pady=10)
        
        # Show default description
        self.show_cluster_description(1)  # Default to balanced picks

        # Plot selector
        plot_frame = tk.Frame(self, bg='#f0f0f0')
        plot_frame.pack(pady=10)
        
        plot_label = tk.Label(plot_frame, text='📈 Analysis Visualizations', 
                             font=('Arial Rounded MT Bold', 14), bg='#f0f0f0', fg='#22223b')
        plot_label.pack(pady=(0, 10))
        
        self.plot_var = tk.StringVar(value=list(self.plot_funcs.keys())[0])
        for name in self.plot_funcs:
            btn = ttk.Radiobutton(plot_frame, text=name, variable=self.plot_var, 
                                value=name, command=self.update_plot)
            btn.pack(side='left', padx=8)

        # --- Enhanced Plot Area ---
        self.plot_canvas = None
        self.plot_card = tk.Frame(self, bg='#e9ecef', bd=2, relief='ridge')
        self.plot_card.pack(pady=30, padx=60, fill='both', expand=True)
        self.plot_title_label = tk.Label(self.plot_card, text='', font=('Arial Rounded MT Bold', 17), bg='#e9ecef', fg='#22223b')
        self.plot_title_label.pack(pady=(16, 0))
        # Square plot area for balanced chart
        self.plot_area = tk.Frame(self.plot_card, bg='#e9ecef')
        self.plot_area.pack(pady=(12, 40), padx=80, fill='both', expand=True)
        self.plot_area.pack_propagate(True)
        self.update_plot()

        # Navigation
        nav = tk.Frame(self, bg='#f0f0f0')
        nav.pack(side='bottom', fill='x', pady=10)
        ttk.Button(nav, text='🔍 Product Explorer', 
                  command=lambda: self.controller.show_screen('ProductExplorerScreen')).pack(side='left', padx=10)
        ttk.Button(nav, text='ℹ️ About', 
                  command=lambda: self.controller.show_screen('AboutScreen')).pack(side='left', padx=10)

    def show_cluster_description(self, cluster_num):
        """Show description for a specific cluster"""
        description = self.cluster_descriptions.get(cluster_num, 
                                                   f"Cluster {cluster_num} contains various devices.")
        self.description_label.config(text=description)

    def show_best_choice(self):
        """Highlight the best choice for most students (Cluster 1)"""
        messagebox.showinfo("🎯 Best Student Choice", 
                           "Based on our analysis, Cluster 1 (Balanced Picks) is recommended for most students!\n\n"
                           "Why?\n"
                           "• Great balance of price and performance\n"
                           "• Suitable for academic tasks, programming, and moderate gaming\n"
                           "• Most popular choice among students\n"
                           "• Good value for money")

    def compare_clusters(self):
        """Show detailed comparison of all clusters"""
        comparison_window = tk.Toplevel(self)
        comparison_window.title("🔍 Cluster Comparison")
        comparison_window.geometry("800x600")
        comparison_window.configure(bg='#f0f0f0')
        
        # Create comparison table
        comparison_frame = tk.Frame(comparison_window, bg='#f0f0f0')
        comparison_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        title = tk.Label(comparison_frame, text="Detailed Cluster Comparison", 
                        font=('Arial Rounded MT Bold', 18), bg='#f0f0f0', fg='#22223b')
        title.pack(pady=(0, 20))
        
        # Get cluster statistics
        summary_df = get_cluster_summary(self.data)
        
        # Create comparison table
        columns = ['Category', 'Product Count', 'Average Price', 'Max Price', 'Most Common Category', 'Description']
        tree = ttk.Treeview(comparison_frame, columns=columns, show='headings', height=6)
        
        for col in columns:
            tree.heading(col, text=col)
            if col in ['Category', 'Description']:
                tree.column(col, width=200)
            else:
                tree.column(col, width=100)
        
        for _, row in summary_df.iterrows():
            cluster_num = int(row['Cluster'])
            category_label = self.cluster_labels.get(cluster_num, f"Cluster {cluster_num}")
            description = self.cluster_descriptions.get(cluster_num, "General use devices.")
            
            tree.insert('', tk.END, values=[
                category_label,
                row['Product Count'],
                f"${row['Average Price']:.0f}",
                f"${row['Max Price']:.0f}",
                row['Most Common Category'],
                description
            ])
        
        tree.pack(fill='both', expand=True)

    def show_budget_filter(self):
        """Show budget-based filtering options"""
        budget_window = tk.Toplevel(self)
        budget_window.title("💰 Budget Filter")
        budget_window.geometry("500x400")
        budget_window.configure(bg='#f0f0f0')
        
        # Budget options
        budget_frame = tk.Frame(budget_window, bg='#f0f0f0')
        budget_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        title = tk.Label(budget_frame, text="What's your budget range?", 
                        font=('Arial Rounded MT Bold', 16), bg='#f0f0f0', fg='#22223b')
        title.pack(pady=(0, 20))
        
        budget_var = tk.StringVar()
        
        budgets = [
            ("Under $500", "Budget-friendly devices for basic needs"),
            ("$500 - $1000", "Balanced devices for most students"),
            ("$1000 - $2000", "High-performance devices for demanding tasks"),
            ("Over $2000", "Ultra-premium devices for professional work")
        ]
        
        for budget, description in budgets:
            frame = tk.Frame(budget_frame, bg='#f0f0f0')
            frame.pack(pady=5, fill='x')
            
            radio = ttk.Radiobutton(frame, text=budget, variable=budget_var, value=budget)
            radio.pack(side='left')
            
            desc = tk.Label(frame, text=description, font=('Arial', 10), 
                           bg='#f0f0f0', fg='#666666')
            desc.pack(side='left', padx=(10, 0))
        
        # Recommendation button
        def show_recommendation():
            budget = budget_var.get()
            if budget:
                cluster_map = {
                    "Under $500": 2,
                    "$500 - $1000": 1,
                    "$1000 - $2000": 0,
                    "Over $2000": 3
                }
                recommended_cluster = cluster_map.get(budget, 1)
                cluster_label = self.cluster_labels.get(recommended_cluster, f"Cluster {recommended_cluster}")
                cluster_desc = self.cluster_descriptions.get(recommended_cluster, "")
                
                messagebox.showinfo("💡 Recommendation", 
                                   f"Based on your budget ({budget}), we recommend:\n\n"
                                   f"{cluster_label}\n\n"
                                   f"{cluster_desc}\n\n"
                                   f"Click 'Product Explorer' to browse devices in this category!")
        
        ttk.Button(budget_frame, text="💡 Get Recommendation", 
                  command=show_recommendation).pack(pady=20)

    def on_plot_area_resize(self, event):
        # Redraw the plot to fit the new size
        self.update_plot()

    def update_plot(self):
        # Always clear plot_area before adding new widgets
        for widget in self.plot_area.winfo_children():
            widget.destroy()
        self.plot_canvas = None

        # Set dynamic plot title
        plot_titles = {
            'Elbow Plot': 'Elbow Method for Optimal k',
            'PCA Cluster Plot': 'PCA Visualization of Clusters',
            'Price Boxplot': 'Price Distribution by Cluster',
            'Silhouette Score': 'Silhouette Score for Different k Values'
        }
        selected_plot = self.plot_var.get()
        self.plot_title_label.config(text=plot_titles.get(selected_plot, selected_plot))

        if not MATPLOTLIB_AVAILABLE or FigureCanvasTkAgg is None:
            error_label = tk.Label(self.plot_area, 
                                 text="❌ Matplotlib is not available.\nPlease install matplotlib to view plots.",
                                 font=('Arial', 14), 
                                 bg='#e9ecef', 
                                 fg='#d32f2f')
            error_label.pack(expand=True)
            return

        # Get the current size of the plot_area
        self.plot_area.update_idletasks()
        width_px = self.plot_area.winfo_width()
        height_px = self.plot_area.winfo_height()
        if width_px < 100 or height_px < 100:
            width_px, height_px = 1200, 800  # fallback defaults

        dpi = 70
        width_in = 80  # for example, 12 inches
        height_in = 90  # for example, 6 inches

        plot_func = self.plot_funcs[selected_plot]
        fig = plot_func(self.data, figsize=(width_in, height_in), dpi=dpi)
        fig.tight_layout(pad=100)  # Use minimal padding

        if fig is None:
            error_label = tk.Label(self.plot_area, 
                                 text="❌ Plot could not be generated.\nMatplotlib may not be properly configured or data is missing.",
                                 font=('Arial', 14), 
                                 bg='#e9ecef', 
                                 fg='#d32f2f')
            error_label.pack(expand=True)
            return

        try:
            self.plot_canvas = FigureCanvasTkAgg(fig, master=self.plot_area)
            self.plot_canvas.draw()
            self.plot_canvas.get_tk_widget().pack(fill='both', expand=True)
        except Exception as e:
            error_label = tk.Label(self.plot_area, 
                                 text=f"❌ Error displaying plot:\n{str(e)}",
                                 font=('Arial', 12), 
                                 bg='#e9ecef', 
                                 fg='#d32f2f')
            error_label.pack(expand=True) 