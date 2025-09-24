#!/usr/bin/env python3
"""
Launcher script for the Gender Dashboard
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if all requirements are installed"""
    try:
        import streamlit
        import pandas
        import plotly
        import matplotlib
        import seaborn
        return True
    except ImportError as e:
        print(f"❌ Missing requirement: {e}")
        print("Please install requirements: pip install -r requirements.txt")
        return False

def main():
    """Launch the Streamlit dashboard"""
    
    print("🚀 Launching Gender in Public Sector Dashboard")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("streamlit_dashboard.py"):
        print("❌ streamlit_dashboard.py not found in current directory")
        print("Please run this script from the dashboard directory")
        return
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check data files
    required_files = [
        "gender_representation_public_sector.csv",
        "gender_clustering_public_sector.csv",
        "gender_paygap_public_sector.csv"
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    if missing_files:
        print(f"❌ Missing data files: {missing_files}")
        print("Please ensure all CSV files are in the current directory")
        return
    
    print("✅ All requirements and data files found")
    print("🌐 Starting Streamlit dashboard...")
    print("📱 The dashboard will open in your default web browser")
    print("🛑 Press Ctrl+C to stop the dashboard")
    print("=" * 50)
    
    try:
        # Launch Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_dashboard.py"])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"❌ Error launching dashboard: {e}")

if __name__ == "__main__":
    main()
