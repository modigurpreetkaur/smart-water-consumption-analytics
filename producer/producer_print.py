# producer_print.py
# Simulates real-time streaming using the Global Water Consumption Dataset

import csv, time, os

# Path to your dataset inside the "data" folder
CSV_PATH = os.path.join(os.path.dirname(__file__), "../data/cleaned_global_water_consumption.csv")

print("Reading file:", CSV_PATH)
print("Starting to stream data...\n")

try:
    with open(CSV_PATH, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            print(f"{i}. Country: {row['Country']}, Year: {row['Year']}, "
                  f"Total Water Consumption: {row['Total Water Consumption (Billion Cubic Meters)']} BCM, "
                  f"Per Capita Use: {row['Per Capita Water Use (Liters per Day)']} L/day, "
                  f"Agricultural Use: {row['Agricultural Water Use (%)']}%, "
                  f"Industrial Use: {row['Industrial Water Use (%)']}%")
            time.sleep(0.5)
except FileNotFoundError:
    print("❌ CSV not found. Please check that the file is inside the 'data' folder.")
