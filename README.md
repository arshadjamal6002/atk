# ☀️ Atk: Solar Irradiance Dashboard

An end-to-end data application that automatically ingests, cleans, and stores raw solar spectrometer data, presenting it in a fully interactive web-based dashboard.

## 🚀 Project Overview

This project tackles the common data engineering challenge of handling raw, oddly-formatted data from scientific instruments. It establishes an automated ETL (Extract, Transform, Load) pipeline that reads complex CSV files from a nested directory, transforms the data into a clean, tidy format, and stores it in a robust SQLite database. The processed data is then served to a user-friendly dashboard built with Streamlit, allowing for dynamic filtering and visualization.

-----

## ✨ Features

  * **Automated Data Ingestion:** Recursively scans a directory to find and process all raw `.CSV` data files.
  * **Robust Data Cleaning:** Handles a complex, multi-row header format and transforms wide-format data into a clean, long format.
  * **Persistent Storage:** Loads all processed data into a local SQLite database, so data is only processed once.
  * **Interactive Dashboard:** A web-based UI to visualize the data.
  * **Dynamic Filtering:** Filter data by Sensor ID and a specific date range.
  * **Rich Visualizations:** View sensor readings over time and explore the full spectral profile at specific moments.

-----

## 🛠️ Tech Stack

  * **Language:** **Python**
  * **Data Manipulation:** **Pandas**
  * **Database:** **SQLite** (via **SQLAlchemy**)
  * **Dashboard:** **Streamlit**
  * **Plotting:** **Plotly**

-----

## ⚙️ Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### **Prerequisites**

  * Python 3.8 or higher
  * pip (Python package installer)

### **Installation**

1.  **Clone the repository (or download the project folder)**
    ```bash
    git clone https://your-repository-url.com/solar_dashboard_project.git
    cd solar_dashboard_project
    ```
2.  **Create and activate a virtual environment (Recommended)**
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install the required dependencies**
    Create a file named `requirements.txt` in the main project folder and add the following lines:
    ```text
    pandas
    sqlalchemy
    streamlit
    plotly
    ```
    Then run the installation command:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Add your data**
    Place your raw `.CSV` files inside the `data/` directory.

-----

## 🏃‍♀️ Usage

The application is run in two simple steps: first, ingest the data, and second, launch the dashboard.

### **Step 1: Run the ETL Pipeline**

This script finds all your CSV files, cleans them, and loads them into the `solar_data.db` database. **You only need to run this when you add new data files.**

```bash
python etl_scripts/ingest.py
```

### **Step 2: Launch the Dashboard**

This command starts the web server and opens the interactive dashboard in your browser.

```bash
streamlit run dashboard/app.py
```

-----

## 📁 Project Structure

```
solar_dashboard_project/
│
├── data/
│   └── ... (Your raw .CSV files go here)
│
├── dashboard/
│   └── app.py         # The Streamlit dashboard application code
│
├── etl_scripts/
│   └── ingest.py      # The ETL script for data ingestion and cleaning
│
├── solar_data.db      # The SQLite database (created automatically)
├── requirements.txt   # List of Python dependencies
└── README.md          # This file
```

-----

## 💡 Future Improvements

  * **Smarter Ingestion:** Modify the ETL script to only process new, unprocessed files.
  * **Advanced Filtering:** Add filters for time of day or specific wavelength ranges.
  * **Deployment:** Deploy the dashboard to Streamlit Community Cloud to share it with others.
