"""
Matplotlib configuration and import handling
This module ensures matplotlib is properly configured before use
"""

import os
import sys

# Set environment variables for matplotlib
os.environ['MPLBACKEND'] = 'Agg'  # Use non-interactive backend
os.environ['MPLCONFIGDIR'] = os.path.join(os.path.dirname(__file__), 'matplotlib_cache')

# Configure matplotlib before importing
import matplotlib
matplotlib.use('Agg')

# Import matplotlib components with error handling
try:
    import matplotlib.pyplot as plt
    import matplotlib.backends.backend_tkagg as tkagg
    MATPLOTLIB_AVAILABLE = True
    print("✓ Matplotlib successfully imported")
except ImportError as e:
    print(f"✗ Matplotlib import failed: {e}")
    MATPLOTLIB_AVAILABLE = False
    plt = None
    tkagg = None

# Import seaborn with error handling
try:
    import seaborn as sns
    SEABORN_AVAILABLE = True
    print("✓ Seaborn successfully imported")
except ImportError as e:
    print(f"✗ Seaborn import failed: {e}")
    SEABORN_AVAILABLE = False
    sns = None

def is_plotting_available():
    """Check if plotting functionality is available"""
    return MATPLOTLIB_AVAILABLE and SEABORN_AVAILABLE

def get_plotting_status():
    """Get detailed status of plotting libraries"""
    status = {
        'matplotlib': MATPLOTLIB_AVAILABLE,
        'seaborn': SEABORN_AVAILABLE,
        'backend': matplotlib.get_backend() if MATPLOTLIB_AVAILABLE else 'N/A'
    }
    return status 