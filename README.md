## EDA on Covid-19 Dataset

### Overview
This project provides comprehensive exploratory data analysis (EDA) on COVID-19 data from [Our World in Data](https://ourworldindata.org/covid-deaths). The analysis includes both SQL-based exploration and an interactive Python dashboard.

### Features

#### 1. SQL Analysis
The original PostgreSQL analysis (`Covid-SQL Data Exploration .sql`) explores:
- Distribution of COVID cases, deaths, and vaccinations globally
- National, continental, and worldwide patterns
- Population vaccination rates by country
- Death rates and infection rates
- Temporal trends and correlations

#### 2. Interactive Dashboard (NEW!)
A comprehensive Streamlit dashboard with:
- **Global Overview**: Real-time metrics, top 10 countries, death rates
- **Geographic Analysis**: Interactive world maps, continental comparisons
- **Vaccination Tracker**: Multi-country vaccination progress tracking
- **Comparative Analysis**: Side-by-side country comparisons with time-series
- **Advanced Analytics**: Correlation heatmaps, socioeconomic factor analysis, scatter plots

### Quick Start

#### Running the Dashboard
```bash
# Install dependencies
pip install -r requirements.txt

# Launch the dashboard
./run_dashboard.sh

# Or manually
streamlit run covid_dashboard.py
```

The dashboard will open at `http://localhost:8501`

#### Running SQL Analysis
Execute the SQL queries in `Covid-SQL Data Exploration .sql` using PostgreSQL.

### Data Sources
- **CovidDeaths.csv**: Cases, deaths, hospitalizations (26 columns, 85k+ rows)
- **CovidVaccinations.csv**: Vaccinations, testing, socioeconomic factors (37 columns, 85k+ rows)
- **Date Range**: January 2020 - April 2021
- **Coverage**: 219 locations (countries, continents, world)

### Project Structure
```
Covid19-EDA/
├── covid_dashboard.py          # Main dashboard application
├── run_dashboard.sh            # Dashboard launch script
├── requirements.txt            # Python dependencies
├── CovidDeaths.csv            # Deaths dataset
├── CovidVaccinations.csv      # Vaccinations dataset
├── Covid-SQL Data Exploration .sql  # SQL analysis queries
├── DASHBOARD_README.md        # Detailed dashboard documentation
└── README.md                  # This file
```

### Key Insights Available
- Death rate analysis by country and continent
- Infection rates relative to population
- Vaccination rollout effectiveness
- Correlation between GDP, healthcare infrastructure, and outcomes
- Testing coverage and positive rates
- Demographic impact (age, population density)

### Technologies Used
- **SQL**: PostgreSQL for data exploration
- **Python**: Streamlit, Pandas, Plotly for interactive visualization
- **Data Analysis**: NumPy, SciPy

### Learning Outcomes
This project demonstrates:
- PostgreSQL skills with complex queries, JOINs, CTEs, window functions
- Data visualization with interactive dashboards
- Statistical analysis and correlation studies
- Working with large-scale public health datasets

### Documentation
- See `DASHBOARD_README.md` for detailed dashboard documentation
- SQL queries are documented inline in `Covid-SQL Data Exploration .sql`

### Future Enhancements
- Machine learning predictions (ARIMA, Prophet)
- Real-time data updates
- Additional data source integration
- Export functionality for reports
- Mobile-responsive improvements
