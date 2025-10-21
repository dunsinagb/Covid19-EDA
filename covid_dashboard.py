"""
COVID-19 Interactive Dashboard
A comprehensive dashboard for exploring COVID-19 data with interactive visualizations
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="COVID-19 Analytics Dashboard",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and preprocess COVID-19 data"""
    try:
        # Load datasets
        deaths_df = pd.read_csv('CovidDeaths.csv')
        vaccinations_df = pd.read_csv('CovidVaccinations.csv')

        # Rename columns (remove '1' suffix)
        deaths_df = deaths_df.rename(columns={'location1': 'location', 'date1': 'date'})
        vaccinations_df = vaccinations_df.rename(columns={'location1': 'location', 'date1': 'date'})

        # Convert date columns
        deaths_df['date'] = pd.to_datetime(deaths_df['date'])
        vaccinations_df['date'] = pd.to_datetime(vaccinations_df['date'])

        # Merge datasets on common columns
        df = pd.merge(
            deaths_df,
            vaccinations_df,
            on=['iso_code', 'continent', 'location', 'date'],
            how='outer'
        )

        # Clean data
        df = df.sort_values(['location', 'date'])

        # Remove aggregate rows for detailed analysis
        df_countries = df[~df['location'].isin(['World', 'International',
                                                  'European Union', 'Africa',
                                                  'Asia', 'Europe',
                                                  'North America', 'South America',
                                                  'Oceania'])].copy()

        return df, df_countries
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None

@st.cache_data
def calculate_metrics(df, location=None, date_range=None):
    """Calculate key metrics for dashboard"""
    if location:
        df = df[df['location'] == location]

    if date_range:
        df = df[(df['date'] >= date_range[0]) & (df['date'] <= date_range[1])]

    metrics = {
        'total_cases': df['total_cases'].max(),
        'total_deaths': df['total_deaths'].max(),
        'total_vaccinations': df['total_vaccinations'].max(),
        'people_fully_vaccinated': df['people_fully_vaccinated'].max(),
        'population': df['population'].max(),
        'latest_date': df['date'].max()
    }

    # Calculate rates
    if metrics['total_cases'] and metrics['total_cases'] > 0:
        metrics['death_rate'] = (metrics['total_deaths'] / metrics['total_cases']) * 100
    else:
        metrics['death_rate'] = 0

    if metrics['population'] and metrics['population'] > 0:
        metrics['infection_rate'] = (metrics['total_cases'] / metrics['population']) * 100
        metrics['vaccination_rate'] = (metrics['people_fully_vaccinated'] / metrics['population']) * 100
    else:
        metrics['infection_rate'] = 0
        metrics['vaccination_rate'] = 0

    return metrics

def create_world_map(df, metric, title):
    """Create choropleth world map"""
    # Get latest data for each country
    latest_df = df.groupby('location').last().reset_index()

    fig = px.choropleth(
        latest_df,
        locations='iso_code',
        color=metric,
        hover_name='location',
        hover_data={
            'iso_code': False,
            metric: ':,.0f',
            'population': ':,.0f'
        },
        color_continuous_scale='Reds',
        title=title
    )

    fig.update_layout(
        geo=dict(showframe=False, showcoastlines=True),
        height=500,
        margin=dict(l=0, r=0, t=40, b=0)
    )

    return fig

def create_time_series(df, locations, metric_y, title):
    """Create time series plot for multiple locations"""
    fig = go.Figure()

    for location in locations:
        location_data = df[df['location'] == location].copy()
        location_data = location_data.sort_values('date')

        fig.add_trace(go.Scatter(
            x=location_data['date'],
            y=location_data[metric_y],
            mode='lines',
            name=location,
            line=dict(width=2)
        ))

    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=metric_y.replace('_', ' ').title(),
        hovermode='x unified',
        height=400,
        showlegend=True,
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01)
    )

    return fig

def create_comparison_bar(df, countries, metric, title):
    """Create bar chart comparing countries"""
    data = []

    for country in countries:
        country_data = df[df['location'] == country]
        value = country_data[metric].max()
        data.append({'Country': country, 'Value': value})

    comparison_df = pd.DataFrame(data)

    fig = px.bar(
        comparison_df,
        x='Country',
        y='Value',
        title=title,
        color='Value',
        color_continuous_scale='Blues'
    )

    fig.update_layout(height=400, showlegend=False)

    return fig

def create_correlation_heatmap(df):
    """Create correlation heatmap for socioeconomic factors"""
    # Select numerical columns for correlation
    corr_columns = [
        'total_deaths_per_million', 'total_cases_per_million',
        'gdp_per_capita', 'hospital_beds_per_thousand',
        'median_age', 'aged_65_older', 'aged_70_older',
        'diabetes_prevalence', 'cardiovasc_death_rate',
        'human_development_index', 'population_density'
    ]

    # Get latest data and calculate correlation
    latest_df = df.groupby('location').last().reset_index()
    available_columns = [col for col in corr_columns if col in latest_df.columns]
    corr_data = latest_df[available_columns].corr()

    fig = px.imshow(
        corr_data,
        labels=dict(color="Correlation"),
        x=corr_data.columns,
        y=corr_data.columns,
        color_continuous_scale='RdBu_r',
        aspect='auto',
        title='Correlation Matrix: Socioeconomic Factors vs COVID-19 Outcomes'
    )

    fig.update_layout(height=600)

    return fig

def main():
    """Main dashboard function"""

    # Header
    st.markdown('<h1 class="main-header">🦠 COVID-19 Analytics Dashboard</h1>',
                unsafe_allow_html=True)
    st.markdown('---')

    # Load data
    with st.spinner('Loading COVID-19 data...'):
        df_full, df_countries = load_data()

    if df_full is None or df_countries is None:
        st.error("Failed to load data. Please check if CovidDeaths.csv and CovidVaccinations.csv exist.")
        return

    # Sidebar filters
    st.sidebar.header('🔍 Filters')

    # Continent filter
    continents = ['All'] + sorted(df_countries['continent'].dropna().unique().tolist())
    selected_continent = st.sidebar.selectbox('Select Continent', continents)

    # Filter by continent
    if selected_continent != 'All':
        filtered_df = df_countries[df_countries['continent'] == selected_continent]
    else:
        filtered_df = df_countries

    # Country filter
    countries = sorted(filtered_df['location'].unique().tolist())

    # Date range filter
    min_date = df_countries['date'].min().date()
    max_date = df_countries['date'].max().date()

    date_range = st.sidebar.date_input(
        'Date Range',
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(date_range) == 2:
        date_filtered_df = filtered_df[
            (filtered_df['date'] >= pd.Timestamp(date_range[0])) &
            (filtered_df['date'] <= pd.Timestamp(date_range[1]))
        ]
    else:
        date_filtered_df = filtered_df

    # Main tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        '📊 Overview',
        '🌍 Geographic Analysis',
        '💉 Vaccination Tracker',
        '🔬 Comparative Analysis',
        '📈 Advanced Analytics'
    ])

    # TAB 1: Overview
    with tab1:
        st.header('Global Overview')

        # Global metrics
        world_data = df_full[df_full['location'] == 'World']
        world_metrics = calculate_metrics(world_data, date_range=date_range if len(date_range) == 2 else None)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                'Total Cases',
                f"{world_metrics['total_cases']:,.0f}" if world_metrics['total_cases'] else 'N/A'
            )

        with col2:
            st.metric(
                'Total Deaths',
                f"{world_metrics['total_deaths']:,.0f}" if world_metrics['total_deaths'] else 'N/A',
                delta=f"{world_metrics['death_rate']:.2f}% Death Rate"
            )

        with col3:
            st.metric(
                'Total Vaccinations',
                f"{world_metrics['total_vaccinations']:,.0f}" if world_metrics['total_vaccinations'] else 'N/A'
            )

        with col4:
            st.metric(
                'Fully Vaccinated',
                f"{world_metrics['people_fully_vaccinated']:,.0f}" if world_metrics['people_fully_vaccinated'] else 'N/A'
            )

        st.markdown('---')

        # Top 10 countries by cases
        st.subheader('Top 10 Countries by Total Cases')
        top_cases = date_filtered_df.groupby('location')['total_cases'].max().nlargest(10).reset_index()

        col1, col2 = st.columns(2)

        with col1:
            fig_cases = px.bar(
                top_cases,
                x='location',
                y='total_cases',
                title='Top 10 Countries - Total Cases',
                color='total_cases',
                color_continuous_scale='Reds'
            )
            fig_cases.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig_cases, use_container_width=True)

        with col2:
            # Top 10 by death rate
            death_rate_df = date_filtered_df.groupby('location').agg({
                'total_deaths': 'max',
                'total_cases': 'max'
            }).reset_index()
            death_rate_df['death_rate'] = (death_rate_df['total_deaths'] / death_rate_df['total_cases']) * 100
            death_rate_df = death_rate_df[death_rate_df['total_cases'] > 10000]  # Filter for reliability
            top_death_rate = death_rate_df.nlargest(10, 'death_rate')

            fig_death = px.bar(
                top_death_rate,
                x='location',
                y='death_rate',
                title='Top 10 Countries - Death Rate (Cases > 10k)',
                color='death_rate',
                color_continuous_scale='Reds'
            )
            fig_death.update_layout(showlegend=False, height=400)
            st.plotly_chart(fig_death, use_container_width=True)

    # TAB 2: Geographic Analysis
    with tab2:
        st.header('Geographic Analysis')

        metric_choice = st.selectbox(
            'Select Metric for Map',
            ['total_cases', 'total_deaths', 'total_cases_per_million',
             'total_deaths_per_million', 'people_fully_vaccinated_per_hundred']
        )

        fig_map = create_world_map(
            date_filtered_df,
            metric_choice,
            f'World Map: {metric_choice.replace("_", " ").title()}'
        )
        st.plotly_chart(fig_map, use_container_width=True)

        st.markdown('---')

        # Continental comparison
        st.subheader('Continental Comparison')

        continent_data = df_full[df_full['location'].isin(continents[1:])]
        if len(date_range) == 2:
            continent_data = continent_data[
                (continent_data['date'] >= pd.Timestamp(date_range[0])) &
                (continent_data['date'] <= pd.Timestamp(date_range[1]))
            ]

        continent_metrics = continent_data.groupby('location').agg({
            'total_cases': 'max',
            'total_deaths': 'max',
            'total_vaccinations': 'max'
        }).reset_index()

        col1, col2 = st.columns(2)

        with col1:
            fig_cont_cases = px.pie(
                continent_metrics,
                values='total_cases',
                names='location',
                title='Total Cases by Continent'
            )
            st.plotly_chart(fig_cont_cases, use_container_width=True)

        with col2:
            fig_cont_deaths = px.pie(
                continent_metrics,
                values='total_deaths',
                names='location',
                title='Total Deaths by Continent'
            )
            st.plotly_chart(fig_cont_deaths, use_container_width=True)

    # TAB 3: Vaccination Tracker
    with tab3:
        st.header('Vaccination Progress Tracker')

        # Select countries for comparison
        default_countries = ['United States', 'United Kingdom', 'India', 'Brazil', 'Nigeria']
        default_countries = [c for c in default_countries if c in countries]

        selected_countries_vacc = st.multiselect(
            'Select Countries to Compare',
            countries,
            default=default_countries[:3] if len(default_countries) >= 3 else default_countries
        )

        if selected_countries_vacc:
            # Vaccination progress over time
            fig_vacc_time = create_time_series(
                date_filtered_df,
                selected_countries_vacc,
                'people_fully_vaccinated_per_hundred',
                'Vaccination Progress: People Fully Vaccinated (% of Population)'
            )
            st.plotly_chart(fig_vacc_time, use_container_width=True)

            col1, col2 = st.columns(2)

            with col1:
                # Daily vaccinations
                fig_daily_vacc = create_time_series(
                    date_filtered_df,
                    selected_countries_vacc,
                    'new_vaccinations_smoothed',
                    'Daily Vaccinations (7-day Average)'
                )
                st.plotly_chart(fig_daily_vacc, use_container_width=True)

            with col2:
                # Vaccination rate comparison
                fig_vacc_compare = create_comparison_bar(
                    date_filtered_df,
                    selected_countries_vacc,
                    'people_fully_vaccinated_per_hundred',
                    'Current Vaccination Rate Comparison'
                )
                st.plotly_chart(fig_vacc_compare, use_container_width=True)
        else:
            st.info('Please select at least one country to view vaccination data.')

    # TAB 4: Comparative Analysis
    with tab4:
        st.header('Comparative Country Analysis')

        # Country selection
        selected_countries_comp = st.multiselect(
            'Select Countries to Compare (up to 5)',
            countries,
            default=['United States', 'India', 'Brazil'] if all(c in countries for c in ['United States', 'India', 'Brazil']) else countries[:3],
            max_selections=5
        )

        if selected_countries_comp:
            # Create comparison metrics
            comparison_metrics = []

            for country in selected_countries_comp:
                metrics = calculate_metrics(
                    date_filtered_df[date_filtered_df['location'] == country],
                    date_range=date_range if len(date_range) == 2 else None
                )
                comparison_metrics.append({
                    'Country': country,
                    'Total Cases': metrics['total_cases'],
                    'Total Deaths': metrics['total_deaths'],
                    'Death Rate (%)': metrics['death_rate'],
                    'Infection Rate (%)': metrics['infection_rate'],
                    'Vaccination Rate (%)': metrics['vaccination_rate']
                })

            comp_df = pd.DataFrame(comparison_metrics)
            st.dataframe(comp_df.style.format({
                'Total Cases': '{:,.0f}',
                'Total Deaths': '{:,.0f}',
                'Death Rate (%)': '{:.2f}',
                'Infection Rate (%)': '{:.2f}',
                'Vaccination Rate (%)': '{:.2f}'
            }), use_container_width=True)

            st.markdown('---')

            # Time series comparisons
            col1, col2 = st.columns(2)

            with col1:
                fig_cases_comp = create_time_series(
                    date_filtered_df,
                    selected_countries_comp,
                    'new_cases_smoothed',
                    'Daily New Cases (7-day Average)'
                )
                st.plotly_chart(fig_cases_comp, use_container_width=True)

            with col2:
                fig_deaths_comp = create_time_series(
                    date_filtered_df,
                    selected_countries_comp,
                    'new_deaths_smoothed',
                    'Daily New Deaths (7-day Average)'
                )
                st.plotly_chart(fig_deaths_comp, use_container_width=True)
        else:
            st.info('Please select at least one country to compare.')

    # TAB 5: Advanced Analytics
    with tab5:
        st.header('Advanced Analytics')

        # Correlation analysis
        st.subheader('Socioeconomic Factors Correlation Analysis')

        fig_corr = create_correlation_heatmap(date_filtered_df)
        st.plotly_chart(fig_corr, use_container_width=True)

        st.markdown('---')

        # Scatter plots for factor analysis
        st.subheader('Factor Analysis')

        col1, col2 = st.columns(2)

        with col1:
            x_metric = st.selectbox(
                'X-Axis Metric',
                ['gdp_per_capita', 'hospital_beds_per_thousand', 'median_age',
                 'aged_65_older', 'human_development_index', 'population_density'],
                key='x_metric'
            )

        with col2:
            y_metric = st.selectbox(
                'Y-Axis Metric',
                ['total_deaths_per_million', 'total_cases_per_million',
                 'people_fully_vaccinated_per_hundred'],
                key='y_metric'
            )

        # Create scatter plot
        scatter_df = date_filtered_df.groupby('location').last().reset_index()
        scatter_df = scatter_df.dropna(subset=[x_metric, y_metric])

        fig_scatter = px.scatter(
            scatter_df,
            x=x_metric,
            y=y_metric,
            color='continent',
            size='population',
            hover_name='location',
            title=f'{y_metric.replace("_", " ").title()} vs {x_metric.replace("_", " ").title()}',
            trendline='ols'
        )

        fig_scatter.update_layout(height=500)
        st.plotly_chart(fig_scatter, use_container_width=True)

        st.markdown('---')

        # Testing data analysis
        st.subheader('Testing Coverage Analysis')

        testing_countries = st.multiselect(
            'Select Countries for Testing Analysis',
            countries,
            default=['United States', 'Germany', 'South Korea'] if all(c in countries for c in ['United States', 'Germany', 'South Korea']) else countries[:3],
            key='testing_countries'
        )

        if testing_countries:
            fig_testing = create_time_series(
                date_filtered_df,
                testing_countries,
                'positive_rate',
                'Positive Test Rate Over Time'
            )
            st.plotly_chart(fig_testing, use_container_width=True)

if __name__ == '__main__':
    main()
