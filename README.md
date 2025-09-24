# Gender in Public Sector Dashboard

A comprehensive Streamlit dashboard analyzing women's representation and pay equity in public sector employment globally, based on World Bank data.

## Features

- **Interactive Line Chart**: Shows women's representation in public employment over time by region
- **Boxplot Analysis**: Displays gender pay ratio distribution by income group
- **Bar Chart**: Illustrates women's representation across different public sector subgroups
- **Animated Visualization**: Shows changes in representation over time
- **Interactive Controls**: Filter by year range, regions, income groups, and subgroups

## Data Sources

The dashboard uses three main datasets:
- `gender_representation_public_sector.csv`: Overall female share in public sector
- `gender_clustering_public_sector.csv`: Female share by industry/occupation
- `gender_paygap_public_sector.csv`: Female-to-male wage ratios

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure all CSV files are in the same directory as the dashboard script.

## Running the Dashboard

### Option 1: Using the launcher script (Recommended)
```bash
python3 run_dashboard.py
```

### Option 2: Direct Streamlit command
```bash
streamlit run streamlit_dashboard.py
```

The dashboard will open in your default web browser at `http://localhost:8501`.

### Option 3: Quick test
```bash
python3 test_data.py  # Verify data and dependencies
```

## Usage

1. **Year Range**: Use the slider to select the time period for analysis
2. **Regions**: Select specific regions to focus your analysis
3. **Income Groups**: Filter by country income levels
4. **Subgroups**: Choose specific public sector categories
5. **Year Selection**: Pick a specific year for subgroup analysis

## Visualizations

### 1. Women in Public Employment Over Time
- Interactive line chart showing regional trends
- Hover for detailed information
- Multiple regions can be compared simultaneously

### 2. Gender Pay Ratio Distribution
- Boxplot showing wage ratio distribution by income group
- Red dashed line indicates parity (1.0)
- Shows median, quartiles, and outliers

### 3. Women's Representation by Subgroup
- Horizontal bar chart showing percentage of women in different public sector roles
- Sorted by representation level
- Annotations show exact percentages

### 4. Animated Time Series
- Animated bar chart showing changes over time
- Play button to start/stop animation
- Shows evolution of representation across subgroups

## Data Processing

The dashboard processes data similar to the original `app.py` script:
- Converts proportions to percentages for better readability
- Handles missing values and data type conversions
- Aggregates data by region and year for trend analysis
- Filters and cleans data based on user selections

## Customization

The dashboard includes custom CSS styling for:
- Professional appearance
- Consistent color scheme
- Responsive layout
- Interactive elements

## Technical Details

- Built with Streamlit for easy deployment and sharing
- Uses Plotly for interactive visualizations
- Cached data loading for performance
- Responsive design for different screen sizes
# streamlit_gender
