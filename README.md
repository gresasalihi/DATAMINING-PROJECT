# Smart Device Clustering for Students

## Overview

This project is an interactive desktop application that demonstrates smart device clustering for students, using real product data and advanced machine learning techniques. It helps students explore, compare, and select academic devices (laptops, smartphones, tablets, etc.) based on their needs and budget.

## Features

- **Cluster Analysis & Summary:** Devices are grouped into clusters (e.g., High-end, Balanced, Budget) using KMeans and visualized with interactive plots.
- **Interactive Visualizations:** Includes Elbow Plot, PCA Cluster Plot, Price Boxplot, and Silhouette Score to help understand clustering and device distribution.
- **Product Explorer:** Search, filter, and sort products by cluster, price, and category.
- **Modern GUI:** Built with Tkinter for a user-friendly experience, including navigation between Dashboard, Product Explorer, and About screens.
- **Data Pipeline:** Includes scripts for scraping product data from Newegg, cleaning, transforming, and clustering the dataset.

## How It Works

1. **Data Collection:**
   - `scripts/newegg_scraper.py` scrapes product data from Newegg for various categories.
2. **Data Cleaning & Transformation:**
   - `scripts/clean_newegg_data.py` and `scripts/transform_data.py` clean and prepare the raw data.
3. **Clustering:**
   - `scripts/cluster_analysis.py` applies KMeans clustering to group devices based on features like price, RAM, and storage.
   - Results are saved in `data/clustered_newegg_products.csv`.
4. **Visualization & Exploration:**
   - The main app (`run_app.py` or `ui_app.py`) loads clustered data and provides interactive screens:
     - **Dashboard:** Cluster summary, visualizations, and cluster descriptions for students.
     - **Product Explorer:** Search/filter devices by cluster and category.
     - **About:** Project info and credits.

## Getting Started

1. **Install Python 3.10+**
2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```powershell
   python run_app.py
   ```
   Or directly:
   ```powershell
   python ui_app.py
   ```

## Project Structure

- `run_app.py`, `ui_app.py`: Main application entry points
- `screens/`: GUI screens (Dashboard, Product Explorer, About, Splash)
- `visualizations/`: Plotting functions for cluster analysis
- `scripts/`: Data scraping, cleaning, clustering scripts
- `data/`: CSV datasets (raw, cleaned, clustered)
- `utils.py`, `matplotlib_config.py`: Utility and plotting configuration

## Credits

- Developed by: Gresa Salihi
- Academic Year: 2025

## License

This project uses open-source libraries and data. See individual scripts and third-party notices for details.
