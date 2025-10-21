#!/bin/bash

# COVID-19 Dashboard Launch Script
# This script launches the interactive Streamlit dashboard

echo "======================================"
echo "  COVID-19 Analytics Dashboard"
echo "======================================"
echo ""
echo "Starting Streamlit server..."
echo "The dashboard will open in your browser at http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Run streamlit
streamlit run covid_dashboard.py
