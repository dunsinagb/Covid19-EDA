# COVID-19 Interactive Dashboard

A comprehensive, interactive dashboard for exploring COVID-19 data with advanced visualizations and analytics.

## Features

### 1. Overview Tab
- Global COVID-19 metrics (cases, deaths, vaccinations)
- Top 10 countries by total cases
- Top 10 countries by death rate
- Real-time KPI cards

### 2. Geographic Analysis Tab
- Interactive world choropleth maps
- Multiple metrics visualization (cases, deaths, vaccinations per capita)
- Continental comparison with pie charts
- Filter by continent and date range

### 3. Vaccination Tracker Tab
- Multi-country vaccination progress comparison
- Time-series tracking of vaccination rates
- Daily vaccination trends (7-day average)
- Side-by-side country comparisons

### 4. Comparative Analysis Tab
- Compare up to 5 countries simultaneously
- Detailed metrics table with formatting
- Daily new cases and deaths trends
- Interactive time-series plots

### 5. Advanced Analytics Tab
- Correlation heatmap for socioeconomic factors
- Factor analysis with customizable scatter plots
- GDP, HDI, hospital beds, age demographics vs COVID outcomes
- Testing coverage and positive rate analysis
- Trendline analysis

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Dashboard

From the Covid19-EDA directory, run:

```bash
streamlit run covid_dashboard.py
```

The dashboard will automatically open in your default web browser at `http://localhost:8501`

## Usage Guide

### Sidebar Filters
- **Continent Filter**: Filter data by specific continents or view all
- **Date Range**: Select custom date ranges for analysis

### Interactive Features
- **Hover**: Hover over charts to see detailed tooltips
- **Zoom**: Click and drag to zoom into specific areas
- **Pan**: Shift + drag to pan across charts
- **Download**: Use the camera icon to download charts as PNG
- **Multi-select**: Select multiple countries for comparison

### Navigation
Use the tabs at the top to switch between different analysis views:
- Overview
- Geographic Analysis
- Vaccination Tracker
- Comparative Analysis
- Advanced Analytics

## Data Sources

The dashboard uses two main datasets:
- `CovidDeaths.csv` - Cases, deaths, hospitalizations
- `CovidVaccinations.csv` - Vaccinations, testing, socioeconomic factors

Data source: [Our World in Data](https://ourworldindata.org/covid-deaths)

## Key Metrics Explained

### Death Rate
Percentage of confirmed cases that resulted in death
Formula: `(Total Deaths / Total Cases) × 100`

### Infection Rate
Percentage of population that contracted COVID-19
Formula: `(Total Cases / Population) × 100`

### Vaccination Rate
Percentage of population fully vaccinated
Formula: `(Fully Vaccinated / Population) × 100`

### Positive Rate
Percentage of tests that return positive results
Higher rates may indicate insufficient testing coverage

## Tips for Analysis

1. **Compare Similar Countries**: Select countries with similar GDP or population for meaningful comparisons
2. **Use Date Filters**: Focus on specific waves or time periods
3. **Check Correlations**: Use the Advanced Analytics tab to identify relationships between factors
4. **Monitor Trends**: 7-day averages smooth out daily reporting variations
5. **Consider Context**: Population-adjusted metrics (per million/hundred) allow fair comparisons

## Troubleshooting

### Dashboard won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that CSV files exist in the same directory as the dashboard

### Data not loading
- Verify `CovidDeaths.csv` and `CovidVaccinations.csv` are in the working directory
- Check file permissions

### Performance issues
- Use date filters to reduce data volume
- Select fewer countries for comparison
- Close other browser tabs

## Technologies Used

- **Streamlit**: Interactive web framework
- **Plotly**: Advanced visualization library
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

## Future Enhancements

Potential additions:
- Machine learning predictions
- Export functionality for reports
- Additional data sources integration
- Real-time data updates
- Mobile-responsive design improvements

## License

This dashboard is for educational and analytical purposes.

## Contact

For issues or suggestions, please open an issue in the repository.
