#!/usr/bin/env python3
"""
Test script to verify data files and dashboard functionality
"""

import pandas as pd
import numpy as np

def test_data_files():
    """Test if all required data files exist and are properly formatted"""
    
    files_to_check = [
        "gender_representation_public_sector.csv",
        "gender_clustering_public_sector.csv", 
        "gender_paygap_public_sector.csv"
    ]
    
    print("🔍 Checking data files...")
    
    for file in files_to_check:
        try:
            df = pd.read_csv(file)
            print(f"✅ {file}: {len(df)} rows, {len(df.columns)} columns")
            
            # Check for required columns
            if file == "gender_representation_public_sector.csv":
                required_cols = ["Country Name", "Region", "Year", "Value"]
            elif file == "gender_clustering_public_sector.csv":
                required_cols = ["Country Name", "Year", "Value", "Subgroup"]
            elif file == "gender_paygap_public_sector.csv":
                required_cols = ["Country Name", "Income Group", "Year", "Value"]
            
            missing_cols = [col for col in required_cols if col not in df.columns]
            if missing_cols:
                print(f"⚠️  Missing columns in {file}: {missing_cols}")
            else:
                print(f"✅ All required columns present in {file}")
                
        except FileNotFoundError:
            print(f"❌ {file}: File not found")
        except Exception as e:
            print(f"❌ {file}: Error reading file - {e}")
    
    print("\n📊 Data Summary:")
    
    # Test representation data
    try:
        rep_df = pd.read_csv("gender_representation_public_sector.csv")
        rep_df["Year"] = pd.to_numeric(rep_df["Year"], errors="coerce")
        rep_df["Value"] = pd.to_numeric(rep_df["Value"], errors="coerce")
        
        print(f"Representation data: {len(rep_df)} records")
        print(f"Countries: {rep_df['Country Code'].nunique()}")
        print(f"Regions: {rep_df['Region'].nunique()}")
        print(f"Years: {rep_df['Year'].min()} - {rep_df['Year'].max()}")
        print(f"Avg representation: {rep_df['Value'].mean():.3f}")
        
    except Exception as e:
        print(f"Error with representation data: {e}")
    
    # Test clustering data
    try:
        cluster_df = pd.read_csv("gender_clustering_public_sector.csv")
        if "Subgroup" not in cluster_df.columns:
            cluster_df["Subgroup"] = cluster_df["Indicator Name"].str.split(":", n=1).str[-1].str.strip()
        
        print(f"\nClustering data: {len(cluster_df)} records")
        print(f"Subgroups: {cluster_df['Subgroup'].nunique()}")
        print(f"Sample subgroups: {list(cluster_df['Subgroup'].unique()[:5])}")
        
    except Exception as e:
        print(f"Error with clustering data: {e}")
    
    # Test pay gap data
    try:
        pay_df = pd.read_csv("gender_paygap_public_sector.csv")
        pay_df["Value"] = pd.to_numeric(pay_df["Value"], errors="coerce")
        
        print(f"\nPay gap data: {len(pay_df)} records")
        print(f"Income groups: {pay_df['Income Group'].nunique()}")
        print(f"Avg pay ratio: {pay_df['Value'].mean():.3f}")
        
    except Exception as e:
        print(f"Error with pay gap data: {e}")

def test_dashboard_imports():
    """Test if all required packages can be imported"""
    
    print("\n🔧 Testing package imports...")
    
    packages = [
        ("streamlit", "st"),
        ("pandas", "pd"),
        ("numpy", "np"),
        ("plotly.express", "px"),
        ("plotly.graph_objects", "go"),
        ("matplotlib.pyplot", "plt"),
        ("seaborn", "sns")
    ]
    
    for package, alias in packages:
        try:
            exec(f"import {package} as {alias}")
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {e}")

if __name__ == "__main__":
    print("🚀 Testing Gender Dashboard Data and Dependencies")
    print("=" * 50)
    
    test_data_files()
    test_dashboard_imports()
    
    print("\n" + "=" * 50)
    print("✅ Data validation complete!")
    print("\nTo run the dashboard:")
    print("streamlit run streamlit_dashboard.py")
