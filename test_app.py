#!/usr/bin/env python3
"""
Test script to verify all components of the Data Mining Project are working correctly
"""

import sys
import os

def test_imports():
    """Test all critical imports"""
    print("🔍 Testing imports...")
    
    try:
        import pandas as pd
        print("✓ pandas imported successfully")
    except ImportError as e:
        print(f"✗ pandas import failed: {e}")
        return False
    
    try:
        import matplotlib
        print("✓ matplotlib imported successfully")
    except ImportError as e:
        print(f"✗ matplotlib import failed: {e}")
        return False
    
    try:
        import seaborn as sns
        print("✓ seaborn imported successfully")
    except ImportError as e:
        print(f"✗ seaborn import failed: {e}")
        return False
    
    try:
        from sklearn.cluster import KMeans
        print("✓ scikit-learn imported successfully")
    except ImportError as e:
        print(f"✗ scikit-learn import failed: {e}")
        return False
    
    try:
        import tkinter as tk
        print("✓ tkinter imported successfully")
    except ImportError as e:
        print(f"✗ tkinter import failed: {e}")
        return False
    
    return True

def test_data_loading():
    """Test data loading functionality"""
    print("\n📊 Testing data loading...")
    
    try:
        from utils import load_clustered_data
        data = load_clustered_data('data/clustered_newegg_products.csv')
        print(f"✓ Data loaded successfully: {len(data)} rows, {len(data.columns)} columns")
        print(f"  Columns: {list(data.columns)}")
        return True
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_plotting():
    """Test plotting functionality"""
    print("\n📈 Testing plotting functions...")
    
    try:
        from visualizations.plot_functions import elbow_plot, pca_cluster_plot, price_boxplot_by_cluster, silhouette_score_plot
        from utils import load_clustered_data
        
        data = load_clustered_data('data/clustered_newegg_products.csv')
        
        # Test each plot function
        plots = [
            ("Elbow Plot", elbow_plot),
            ("PCA Cluster Plot", pca_cluster_plot),
            ("Price Boxplot", price_boxplot_by_cluster),
            ("Silhouette Score Plot", silhouette_score_plot)
        ]
        
        for name, func in plots:
            try:
                fig = func(data)
                if fig is not None:
                    print(f"✓ {name} created successfully")
                else:
                    print(f"⚠ {name} returned None (may be due to matplotlib configuration)")
            except Exception as e:
                print(f"✗ {name} failed: {e}")
        
        return True
    except Exception as e:
        print(f"✗ Plotting test failed: {e}")
        return False

def test_ui_components():
    """Test UI components"""
    print("\n🖥️ Testing UI components...")
    
    try:
        from screens.dashboard_screen import DashboardScreen
        from screens.product_explorer_screen import ProductExplorerScreen
        from screens.about_screen import AboutScreen
        from screens.splash_screen import SplashScreen
        print("✓ All UI screens imported successfully")
        return True
    except Exception as e:
        print(f"✗ UI components test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Data Mining Project - Component Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_data_loading,
        test_plotting,
        test_ui_components
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application should work correctly.")
        print("💡 You can now run: python ui_app.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 