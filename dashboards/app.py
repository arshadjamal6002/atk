# In dashboard/app.py
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# --- Page Configuration ---
# Set the title and layout for your dashboard
st.set_page_config(
    page_title="Atk: Solar Sensor Dashboard",
    layout="wide"
)

# --- Database Connection ---
# This points to the database file we created in the previous step
DB_URL = 'sqlite:///D:\\atakan\\eko\\sensor_data.db'
engine = create_engine(DB_URL)

# --- Data Loading Function ---
# st.cache_data tells Streamlit to be smart and not reload the data
# every time you interact with the app, making it much faster.
@st.cache_data(ttl=600) # Cache the data for 10 minutes
def load_data(query):
    # This function takes a SQL query and returns a pandas DataFrame
    df = pd.read_sql(query, engine)
    # Important for SQLite: explicitly convert the 'Timestamp' column to a datetime format
    if 'Timestamp' in df.columns:
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    return df

# --- Main Application ---
st.title("☀️ Solar Irradiance Spectrometer Dashboard")
st.markdown("An interactive dashboard to visualize sensor readings.")

# --- Sidebar for Filters ---
st.sidebar.header("Dashboard Filters")

# Fetch all unique sensor IDs from the database to populate the dropdown
try:
    sensor_ids = load_data("SELECT DISTINCT \"SensorID\" FROM sensor_readings;")["SensorID"].tolist()
    selected_sensor = st.sidebar.selectbox("Select Sensor ID", sensor_ids)

    # --- Fetch data based on the selected filter ---
    query = f"""
        SELECT "Timestamp", "Wavelength", "Reading"
        FROM sensor_readings
        WHERE "SensorID" = '{selected_sensor}'
        ORDER BY "Timestamp", "Wavelength";
    """
    filtered_data = load_data(query)

    st.header(f"Displaying Data for Sensor: {selected_sensor}")
    st.markdown(f"Found **{len(filtered_data)}** data points for this sensor.")

    # --- Data Visualizations ---
    if not filtered_data.empty:
        st.subheader("Sensor Reading Over Time (at 550nm Wavelength)")
        
        # Line chart for a specific wavelength (550nm is good for visible light)
        data_550nm = filtered_data[filtered_data['Wavelength'] == 550.0]
        fig_line = px.line(data_550nm, x="Timestamp", y="Reading", title="Reading at 550nm", markers=True)
        st.plotly_chart(fig_line, use_container_width=True)

        st.subheader("Latest Spectral Profile")
        
        # Get the most recent timestamp in the data to show the latest spectrum
        latest_timestamp = filtered_data['Timestamp'].max()
        latest_data = filtered_data[filtered_data['Timestamp'] == latest_timestamp]
        
        fig_bar = px.bar(latest_data, x="Wavelength", y="Reading", title=f"Spectrum at {latest_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        st.plotly_chart(fig_bar, use_container_width=True)

        st.subheader("Raw Data")
        st.dataframe(filtered_data) # Display the raw filtered data in a table
    else:
        st.warning("No data found for the selected sensor.")

except Exception as e:
    st.error(f"An error occurred: {e}")
    st.warning("Please ensure the ingestion script has been run successfully and the 'solar_data.db' file exists.")