import pandas as pd
import sqlite3
from datetime import datetime

#defining function
def combine_sales_weather():
    today = datetime.today().strftime('%Y-%m-%d')
    sales_filename = "sales_2026-07-07.csv"

    print("=" * 50)
    print("ETL PIPELINE - Combining Sales and Weather Data")
    print("=" * 50)

    print(f"\n Step 1: Reading sales data...")
    print(f"File: {sales_filename}")

    try:
        sales_df = pd.read_csv(sales_filename)
        print(f"Found {len(sales_df)} sales records")
    except FileNotFoundError:
        print(f"ERROR: {sales_filename} not found!")
        print("Run 'python3 generate_sales.py' first")
        return

    print(f"\n Step 2: Reading weather data...")
    print(f"File: todays_weather.csv")

    try:
        weather_df = pd.read_csv("todays_weather.csv")
        print(f"Weather data loaded")
        print(f"Temperature: {weather_df['Temp_C'][0]} degrees C")
        # REMOVED the line that tried to access 'Condition' because it doesn't exist
    except FileNotFoundError:
        print("ERROR: todays_weather.csv not found")
        print("Run 'python3 fetch_weather.py' first")
        return

    print(f"\n Step 3: Adding weather data to each sale...")

    #add weather columns to sales data
    sales_df['Date'] = today
    # REMOVED: sales_df['Weather_Condition'] because it doesn't exist in weather data
    sales_df['Temperature'] = weather_df['Temp_C'][0]
    sales_df['Rain_mm'] = weather_df['Rain_mm'][0]
    sales_df['Humidity'] = weather_df['Humidity'][0]
    sales_df['Wind_kmh'] = weather_df['Wind_kmh'][0]

    print(f"Added 5 weather columns to sales data")

    #show a preview
    print(f"\n Preview of combined data (first 3 rows):")
    print(sales_df[['Store_Location', 'Product', 'Amount', 'Temperature', 'Rain_mm']].head(3))

    #save to db
    print(f"\n Step 4: Saving to database...")

    #connect to db
    conn = sqlite3.connect('sales_data.db')

    #save data into a table called daily sales
    sales_df.to_sql('daily_sales', conn, if_exists='append', index=False)

    #close connection
    conn.close()

    print(f"Data saved to sales_data.db")

    print(f"\n DATA SUMMARY:")
    print(f"   - Date: {today}")
    print(f"   - Temperature: {weather_df['Temp_C'][0]} degrees C")
    print(f"   - Rainfall: {weather_df['Rain_mm'][0]} mm")
    print(f"   - Humidity: {weather_df['Humidity'][0]}%")
    print(f"   - Wind Speed: {weather_df['Wind_kmh'][0]} km/h")
    print(f"   - Total Sales: ${sales_df['Amount'].sum():,.2f}")
    print(f"   - Average Sale: ${sales_df['Amount'].mean():,.2f}")
    print(f"   - Highest Sale: ${sales_df['Amount'].max():,.2f}")
    print(f"   - Lowest Sale: ${sales_df['Amount'].min():,.2f}")

    print("\n" + "=" * 50)
    print("ETL Pipeline Completed Successfully!")
    print("=" * 50)

if __name__ == "__main__":
    combine_sales_weather()
    