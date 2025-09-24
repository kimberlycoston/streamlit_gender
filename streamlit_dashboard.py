import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns

# Set page config
st.set_page_config(
    page_title="Gender in Public Sector Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .chart-container {
        background-color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .chart-title {
        text-align: center;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 1rem;
        color: #333;
    }
    /* Center all plotly chart titles */
    .js-plotly-plot .plotly .gtitle {
        text-align: center !important;
    }
    /* Additional centering for plotly titles */
    .plotly .gtitle {
        text-align: center !important;
    }
    /* Force center alignment for all chart titles */
    [data-testid="stPlotlyChart"] .plotly .gtitle {
        text-align: center !important;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and process the datasets"""
    try:
        # Load the processed datasets
        rep_df = pd.read_csv("gender_representation_public_sector.csv")
        cluster_df = pd.read_csv("gender_clustering_public_sector.csv")
        pay_df = pd.read_csv("gender_paygap_public_sector.csv")
        
        # Ensure proper data types
        for df in [rep_df, cluster_df, pay_df]:
            df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
            df["Value"] = pd.to_numeric(df["Value"], errors="coerce")
        
        # Create subgroup column for cluster data if it doesn't exist
        if "Subgroup" not in cluster_df.columns:
            cluster_df["Subgroup"] = cluster_df["Indicator Name"].str.split(":", n=1).str[-1].str.strip()
        
        return rep_df, cluster_df, pay_df
    except FileNotFoundError as e:
        st.error(f"Error loading data: {e}")
        st.error("Please ensure the CSV files are in the same directory as this script.")
        return None, None, None

def create_line_chart(rep_df, selected_regions=None, selected_years=None):
    """Create interactive line chart for women in public employment over time"""
    if rep_df is None or rep_df.empty:
        return None
    
    # Filter data
    filtered_df = rep_df.dropna(subset=["Value", "Region", "Year"])
    
    if selected_regions:
        filtered_df = filtered_df[filtered_df["Region"].isin(selected_regions)]
    
    if selected_years:
        filtered_df = filtered_df[
            (filtered_df["Year"] >= selected_years[0]) & 
            (filtered_df["Year"] <= selected_years[1])
        ]
    
    # Aggregate by Region-Year (mean across countries)
    rep_reg = filtered_df.groupby(["Region", "Year"], as_index=False)["Value"].mean()
    
    # Convert proportions to percent
    rep_reg["Percent"] = rep_reg["Value"] * 100
    
    # Create the line chart
    fig = px.line(
        rep_reg, 
        x="Year", 
        y="Percent", 
        color="Region", 
        markers=True,
        title="Women in Public Employment (Regional Average Over Time)",
        labels={"Percent": "Women in public employment (%)", "Year": "Year"}
    )
    
    fig.update_layout(
        hovermode="x unified",
        yaxis_tickformat=".0f",
        height=500,
        showlegend=True,
        title_x=0.5  # Center the title
    )
    
    return fig

def create_boxplot(pay_df, selected_income_groups=None, selected_regions=None, year_range=None):
    """Create boxplot for gender pay ratio by income group"""
    if pay_df is None or pay_df.empty:
        return None
    
    # Use the "mean" wage ratio version
    pay_mean = pay_df[pay_df["Indicator Name"].str.contains("using mean", case=False, na=False)]
    pay_all = pay_mean.dropna(subset=["Value", "Income Group", "Year"])
    
    # Filter by income groups if specified
    if selected_income_groups:
        pay_all = pay_all[pay_all["Income Group"].isin(selected_income_groups)]
    
    # Filter by regions if specified
    if selected_regions:
        pay_all = pay_all[pay_all["Region"].isin(selected_regions)]
    
    # Filter by year range if specified
    if year_range:
        pay_all = pay_all[
            (pay_all["Year"] >= year_range[0]) & 
            (pay_all["Year"] <= year_range[1])
        ]
    
    # Define the correct order for income groups
    income_order = ["Low income", "Lower middle income", "Upper middle income", "High income"]
    
    # Create boxplot
    fig = go.Figure()
    
    # Process data in the correct order
    for group in income_order:
        if group in pay_all["Income Group"].unique():
            group_data = pay_all[pay_all["Income Group"] == group]["Value"]
            fig.add_trace(go.Box(
                y=group_data,
                name=group,
                boxpoints='outliers',
                jitter=0.3,
                pointpos=-1.8
            ))
    
    # Add parity line
    fig.add_hline(y=1.0, line_dash="dash", line_color="red", 
                  annotation_text="Parity (1.0)", annotation_position="top right")
    
    fig.update_layout(
        title="Public-Sector Gender Pay Ratio by Income Group",
        yaxis_title="Female-to-male wage ratio (public sector)",
        xaxis_title="Income Group",
        height=500,
        showlegend=True,
        title_x=0.5  # Center the title
    )
    
    return fig

def create_bar_chart(cluster_df, selected_year=2020, selected_subgroups=None):
    """Create bar chart for women's representation by public sector subgroup"""
    if cluster_df is None or cluster_df.empty:
        return None
    
    # Filter by year
    cl_year = cluster_df[cluster_df["Year"] == selected_year].dropna(subset=["Value", "Subgroup"])
    
    if cl_year.empty:
        st.warning(f"No data available for year {selected_year}")
        return None
    
    # Average across countries
    cl_summary = (cl_year.groupby("Subgroup", as_index=False)["Value"]
                          .mean()
                          .sort_values("Value", ascending=False))
    
    # Focus on key subgroups if specified
    if selected_subgroups:
        cl_summary = cl_summary[cl_summary["Subgroup"].isin(selected_subgroups)]
    
    # Convert values to percentages
    cl_summary["Percent"] = cl_summary["Value"] * 100
    
    # Create horizontal bar chart
    fig = px.bar(
        cl_summary,
        x="Percent",
        y="Subgroup",
        orientation="h",
        title=f"Women's Representation by Public-Sector Job — {selected_year}",
        labels={"Percent": "Women in subgroup (% of public paid employees)", "Subgroup": "Subgroup"}
    )
    
    fig.update_layout(
        height=max(400, len(cl_summary) * 30),
        yaxis={'categoryorder': 'total ascending'},
        xaxis_range=[0, 100],
        title_x=0.5  # Center the title
    )
    
    # Add percentage annotations - position them right after the end of each bar
    for i, v in enumerate(cl_summary["Percent"]):
        # Position the label right after the bar with some padding
        x_position = v + 2  # Add 2% padding after the bar
        fig.add_annotation(
            x=x_position,
            y=i,
            text=f"{v:.1f}%",
            showarrow=False,
            font=dict(size=10, color="black"),
            xanchor="left",  # Anchor to the left so text starts at the position
            bgcolor="white",  # White background to make text readable
            bordercolor="gray",
            borderwidth=1,
            borderpad=2
        )
    
    return fig

def create_wage_ratio_trends(pay_df, selected_income_groups=None, selected_regions=None, year_range=None):
    """Create line chart showing female-to-male wage ratio trends over time"""
    if pay_df is None or pay_df.empty:
        return None
    
    # Use the "mean" wage ratio version
    pay_mean = pay_df[pay_df["Indicator Name"].str.contains("using mean", case=False, na=False)]
    pay_all = pay_mean.dropna(subset=["Value", "Income Group", "Year"])
    
    # Filter by income groups if specified
    if selected_income_groups:
        pay_all = pay_all[pay_all["Income Group"].isin(selected_income_groups)]
    
    # Filter by regions if specified
    if selected_regions:
        pay_all = pay_all[pay_all["Region"].isin(selected_regions)]
    
    # Filter by year range if specified
    if year_range:
        pay_all = pay_all[
            (pay_all["Year"] >= year_range[0]) & 
            (pay_all["Year"] <= year_range[1])
        ]
    
    # Aggregate by Income Group and Year (mean across countries)
    pay_trends = pay_all.groupby(["Income Group", "Year"], as_index=False)["Value"].mean()
    
    # Create line chart
    fig = px.line(
        pay_trends,
        x="Year",
        y="Value",
        color="Income Group",
        markers=True,
        title="Female-to-Male Wage Ratio Trends Over Time",
        labels={"Value": "Female-to-male wage ratio", "Year": "Year"}
    )
    
    # Add parity line
    fig.add_hline(y=1.0, line_dash="dash", line_color="red", 
                  annotation_text="Parity (1.0)", annotation_position="top right")
    
    fig.update_layout(
        hovermode="x unified",
        yaxis_tickformat=".2f",
        height=500,
        showlegend=True,
        title_x=0.5,  # Center the title
        yaxis_range=[0.5, 1.2]  # Set reasonable y-axis range
    )
    
    return fig

def create_animated_bar_chart(cluster_df, selected_subgroups=None):
    """Create animated bar chart showing changes over time"""
    if cluster_df is None or cluster_df.empty:
        return None
    
    # Filter data
    cluster_filtered = cluster_df.dropna(subset=["Value", "Subgroup", "Year"])
    
    if selected_subgroups:
        cluster_filtered = cluster_filtered[cluster_filtered["Subgroup"].isin(selected_subgroups)]
    
    # Aggregate by year and subgroup
    cluster_summary = (cluster_filtered.groupby(["Year", "Subgroup"], as_index=False)["Value"]
                      .mean()
                      .sort_values(["Year", "Value"], ascending=[True, False]))
    
    # Convert to percentages
    cluster_summary["Percent"] = cluster_summary["Value"] * 100
    
    # Create animated bar chart
    fig = px.bar(
        cluster_summary,
        x="Subgroup",
        y="Percent",
        color="Subgroup",
        animation_frame="Year",
        title="Women's Representation by Public-Sector Job Over Time",
        labels={"Percent": "Women in subgroup (%)", "Subgroup": "Subgroup"}
    )
    
    fig.update_layout(
        height=600,
        yaxis_range=[0, 100],
        showlegend=False,
        title_x=0.5  # Center the title
    )
    
    return fig

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<h1 class="main-header">Gender in Public Sector Dashboard</h1>', unsafe_allow_html=True)

    # Load data
    rep_df, cluster_df, pay_df = load_data()
    
    if rep_df is None:
        st.stop()
    
    # Sidebar for controls
    st.sidebar.header("Dashboard Controls")
    
    # Year range selector
    years = sorted([y for y in rep_df["Year"].unique() if pd.notna(y)])
    if years:
        year_range = st.sidebar.slider(
            "Select Year Range",
            min_value=int(min(years)),
            max_value=int(max(years)),
            value=(int(min(years)), int(max(years))),
            step=1
        )
    else:
        year_range = (2000, 2022)
    
    # Region selector
    regions = sorted([r for r in rep_df["Region"].unique() if pd.notna(r)])
    selected_regions = st.sidebar.multiselect(
        "Select Regions",
        options=regions,
        default=regions[:5] if len(regions) > 5 else regions
    )
    
    # Income group selector
    income_groups = sorted([g for g in pay_df["Income Group"].unique() if pd.notna(g)])
    selected_income_groups = st.sidebar.multiselect(
        "Select Income Groups",
        options=income_groups,
        default=income_groups
    )
    
    # Subgroup selector
    subgroups = sorted([s for s in cluster_df["Subgroup"].unique() if pd.notna(s)])
    selected_subgroups = st.sidebar.multiselect(
        "Select Subgroups",
        options=subgroups,
        default=subgroups[:10] if len(subgroups) > 10 else subgroups
    )
    
    # # Specific year for bar chart
    # year_options = sorted([y for y in cluster_df["Year"].unique() if pd.notna(y)])
    # selected_year = st.sidebar.selectbox(
    #     "Select Year for Subgroup Analysis",
    #     options=year_options,
    #     index=len(year_options) - 1 if year_options else 0  # Default to latest year
    # )
    
    # Main content - Boxplot and Line graph side by side
    col1, col2 = st.columns(2)
    
    with col1:
        # st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        # st.subheader("Gender Pay Ratio Distribution")
        
        # Boxplot
        box_fig = create_boxplot(pay_df, selected_income_groups, selected_regions, year_range)
        if box_fig:
            st.plotly_chart(box_fig, use_container_width=True)
        else:
            st.warning("No pay gap data available for the selected filters.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        # st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        # st.subheader("Female-to-Male Wage Ratio Trends Over Time")
        
        # Wage ratio trends line chart
        wage_trends_fig = create_wage_ratio_trends(pay_df, selected_income_groups, selected_regions, year_range)
        if wage_trends_fig:
            st.plotly_chart(wage_trends_fig, use_container_width=True)
        else:
            st.warning("No wage ratio data available for the selected filters.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Second row - Animated chart
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    # st.subheader("Women's Representation Over Time (Animated)")
    
    # Animated bar chart
    anim_fig = create_animated_bar_chart(cluster_df, selected_subgroups)
    if anim_fig:
        st.plotly_chart(anim_fig, use_container_width=True)
    else:
        st.warning("No data available for animated visualization.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    

if __name__ == "__main__":
    main()
