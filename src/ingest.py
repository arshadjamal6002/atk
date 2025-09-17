# # # In etl_scripts/ingest.py
# # from pathlib import Path

# # def find_csv_files(root_path):
# #     """Finds all CSV files in a directory and its subdirectories."""
# #     root_dir = Path(root_path)
# #     print(f"Searching for CSV files in: {root_dir.resolve()}")
# #     csv_files = list(root_dir.rglob('*.CSV'))
# #     return csv_files

# # def main():
# #     # The '../data' means "go up one level from 'etl_scripts' and then into 'data'"
# #     DATA_DIR = 'D:\\atakan\\eko'
    
# #     files = find_csv_files(DATA_DIR)
    
# #     if files:
# #         print("\n✅ Success! Found the following files:")
# #         for file_path in files:
# #             print(f" - {file_path.name}")
# #     else:
# #         print("\n❌ Error: No CSV files were found.")
# #         print("Please check that your files are in the 'data' folder and have a .CSV extension.")

# # if __name__ == '__main__':
# #     main()



# # In etl_scripts/ingest.py
# from pathlib import Path
# import pandas as pd

# def find_csv_files(root_path):
#     """Finds all CSV files in a directory and its subdirectories."""
#     root_dir = Path(root_path)
#     print(f"Searching for CSV files in: {root_dir.resolve()}")
#     csv_files = list(root_dir.rglob('*.CSV'))
#     return csv_files

# def process_solar_file(file_path):
#     """Takes a file path, cleans the data, and returns a tidy DataFrame."""
#     print(f"\nAttempting to process: {file_path.name}")
#     try:
#         # This cleaning logic is based on our initial analysis
#         raw_df = pd.read_csv(file_path, header=None)
        
#         time_row = raw_df.iloc[1, 1:].ffill()
#         sensor_row = raw_df.iloc[3, 1:]
#         new_headers = [f"{t}_{s}" for t, s in zip(time_row, sensor_row)]
        
#         data = pd.read_csv(file_path, header=None, skiprows=8)
#         data.columns = ['Wavelength'] + new_headers
        
#         data_melted = data.melt(id_vars=['Wavelength'], var_name='Time_Sensor', value_name='Reading')
        
#         data_melted[['Time', 'SensorID']] = data_melted['Time_Sensor'].str.split('_', expand=True)
        
#         # Extract date from the first row, handling potential format variations
#         date_str = pd.to_datetime(raw_df.iloc[0, 1]).strftime('%Y-%m-%d')
        
#         data_melted['Timestamp'] = pd.to_datetime(date_str + ' ' + data_melted['Time'])
        
#         df_clean = data_melted[['Timestamp', 'SensorID', 'Wavelength', 'Reading']]
#         df_clean['Reading'] = pd.to_numeric(df_clean['Reading'], errors='coerce')
#         df_clean.dropna(subset=['Reading'], inplace=True)
        
#         return df_clean
#     except Exception as e:
#         print(f"❌ Error processing {file_path.name}: {e}")
#         return None

# def main():
#     DATA_DIR = 'D:\\atakan\\eko'
#     files = find_csv_files(DATA_DIR)
    
#     if files:
#         # --- We will only process the FIRST file for this test ---
#         first_file = files[0]
        
#         cleaned_data = process_solar_file(first_file)
        
#         if cleaned_data is not None:
#             print("\n✅ Success! Here is a preview of the cleaned data:")
#             print(cleaned_data.head()) # Print the first 5 rows
#             print(f"\nTotal cleaned rows: {len(cleaned_data)}")
#     else:
#         print("\n❌ Error: No CSV files were found.")

# if __name__ == '__main__':
#     main()


# In etl_scripts/ingest.py
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

def find_csv_files(root_path):
    """Finds all CSV files in a directory and its subdirectories."""
    root_dir = Path(root_path)
    print(f"Searching for CSV files in: {root_dir.resolve()}")
    csv_files = list(root_dir.rglob('*.CSV'))
    return csv_files

def process_solar_file(file_path):
    """Takes a file path, cleans the data, and returns a tidy DataFrame."""
    try:
        raw_df = pd.read_csv(file_path, header=None)
        time_row = raw_df.iloc[1, 1:].ffill()
        sensor_row = raw_df.iloc[3, 1:]
        new_headers = [f"{t}_{s}" for t, s in zip(time_row, sensor_row)]
        data = pd.read_csv(file_path, header=None, skiprows=8)
        data.columns = ['Wavelength'] + new_headers
        data_melted = data.melt(id_vars=['Wavelength'], var_name='Time_Sensor', value_name='Reading')
        data_melted[['Time', 'SensorID']] = data_melted['Time_Sensor'].str.split('_', expand=True)
        date_str = pd.to_datetime(raw_df.iloc[0, 1]).strftime('%Y-%m-%d')
        data_melted['Timestamp'] = pd.to_datetime(date_str + ' ' + data_melted['Time'])
        
        # --- FIX: Use .copy() to avoid the SettingWithCopyWarning ---
        df_clean = data_melted[['Timestamp', 'SensorID', 'Wavelength', 'Reading']].copy()
        
        df_clean['Reading'] = pd.to_numeric(df_clean['Reading'], errors='coerce')
        df_clean.dropna(subset=['Reading'], inplace=True)
        
        return df_clean
    except Exception as e:
        print(f"❌ Error processing {file_path.name}: {e}")
        return None

def main():
    # Define the path to our SQLite database file.
    # It will be created in the main project folder.
    DB_FILE = 'D:\\atakan\\eko\\sensor_data.db'
    DB_URL = f'sqlite:///{DB_FILE}'

    # Create a database engine to connect to our file
    engine = create_engine(DB_URL)
    
    csv_files = find_csv_files('D:\\atakan\\eko')
    if not csv_files:
        print("No CSV files found.")
        return

    print(f"\nFound {len(csv_files)} files. Starting ingestion process...")

    # Loop through every file, clean it, and load it to the database
    for file in csv_files:
        print(f"Processing {file.name}...")
        clean_df = process_solar_file(file)
        
        if clean_df is not None:
            # Append the cleaned data to a table called 'sensor_readings'
            clean_df.to_sql(
                'sensor_readings',
                engine,
                if_exists='append', # Add data if the table already exists
                index=False
            )
            print(f"  -> Successfully loaded {len(clean_df)} rows from {file.name}.")
    
    print("\n✅ All files have been processed and loaded into the database!")


if __name__ == '__main__':
    main()