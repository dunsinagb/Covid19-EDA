"""Quick test to verify dashboard data loading"""
import pandas as pd
import sys

try:
    print("Testing data loading...")

    # Load datasets
    deaths_df = pd.read_csv('CovidDeaths.csv')
    vaccinations_df = pd.read_csv('CovidVaccinations.csv')

    print(f"✓ CovidDeaths.csv loaded: {len(deaths_df)} rows, {len(deaths_df.columns)} columns")
    print(f"✓ CovidVaccinations.csv loaded: {len(vaccinations_df)} rows, {len(vaccinations_df.columns)} columns")

    # Rename columns
    deaths_df = deaths_df.rename(columns={'location1': 'location', 'date1': 'date'})
    vaccinations_df = vaccinations_df.rename(columns={'location1': 'location', 'date1': 'date'})

    # Convert dates
    deaths_df['date'] = pd.to_datetime(deaths_df['date'])
    vaccinations_df['date'] = pd.to_datetime(vaccinations_df['date'])

    print(f"✓ Date conversion successful")
    print(f"  Date range: {deaths_df['date'].min()} to {deaths_df['date'].max()}")

    # Test merge
    df = pd.merge(
        deaths_df,
        vaccinations_df,
        on=['iso_code', 'continent', 'location', 'date'],
        how='outer'
    )

    print(f"✓ Data merge successful: {len(df)} rows")

    # Test filtering
    countries = df['location'].unique()
    print(f"✓ Found {len(countries)} unique locations")

    # Test some basic metrics
    world_data = df[df['location'] == 'World']
    if len(world_data) > 0:
        print(f"✓ World data available: {len(world_data)} records")
        max_cases = world_data['total_cases'].max()
        print(f"  Max global cases: {max_cases:,.0f}")

    print("\n✅ All tests passed! Dashboard should work correctly.")

except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
