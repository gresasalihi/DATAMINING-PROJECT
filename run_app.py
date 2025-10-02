#!/usr/bin/env python3
"""
Quick startup script for the Data Mining Project
This script ensures everything is properly configured before running the main application
"""

import sys
import os
import subprocess

def main():
    print(" Starting Data Mining Project...")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not os.path.exists('ui_app.py'):
        print(" Error: ui_app.py not found. Please run this script from the project root directory.")
        return False
    
    # Check if virtual environment exists
    if not os.path.exists('venv'):
        print(" Error: Virtual environment not found. Please create it first.")
        return False
    
    # Check if data file exists
    if not os.path.exists('data/clustered_newegg_products.csv'):
        print(" Error: Data file not found. Please ensure data/clustered_newegg_products.csv exists.")
        return False
    
    print("✓ All prerequisites checked successfully!")
    print(" Launching application...")
    print("=" * 40)
    
    try:
        # Import and run the main application
        from ui_app import AppController
        import tkinter as tk
        # from tkinter import ttk  # Not needed here
        
        app = AppController()
        print(" Application started successfully!")
        print(" The GUI window should now be visible.")
        print(" Application is running... (Close the window to exit)")
        
        # Navigation bar and buttons are handled by AppController and its screens, not here
        app.mainloop()
        
        print(" Application closed successfully!")
        return True
        
    except Exception as e:
        print(f" Error starting application: {e}")
        print("\n Troubleshooting tips:")
        print("1. Make sure you're in the project directory")
        print("2. Activate the virtual environment: venv\\Scripts\\activate")
        print("3. Install dependencies: pip install -r requirements.txt")
        print("4. Run: python ui_app.py")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1) 