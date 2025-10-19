Domain : Smart Water Consumption Analytics System

Student:Modi Gurpreetkaur Jaykumar  
School:ESILV  
Date:October 2025  


About the Project

This project is part of the ESILV Big Data Pipeline course.  
It focuses on simulating real-time global water consumption data using a Kaggle dataset.  
The goal is to understand ingestion, storage, and streaming analytics through a simplified end-to-end architecture.


Dataset

Source:[Global Water Consumption Dataset (2000 – 2024)](https://www.kaggle.com/datasets/atharvasoundankar/global-water-consumption-dataset-2000-2024)  
File used:cleaned_global_water_consumption.csv  
Main columns:
- Country  
- Year  
- Total Water Consumption (Billion Cubic Meters)  
- Per Capita Water Use (Liters per Day)  
- Agricultural Water Use (%)  
- Industrial Water Use (%)


Implementation Overview

Folder Structure
smart-water-analytics/
├── producer/
│ └── producer_print.py # Python script to simulate live data stream
├── data/
│ └── cleaned_global_water_consumption.csv
└── docs/
├── producer_output.png # Screenshot of output
└── Report_1_Data_Service_Brief_Modi_Gurpreetkaur_Jaykumar_Smart_Water_Analytics_ESILV.pdf


How to Run
1. Open Command Prompt  
2. Go to your folder:
   cd Desktop\smart-water-analytics\producer

Run the script:
python producer_print.py

The program prints global water-consumption records row by row every 0.5 seconds.
Screenshot of output → saved in docs/producer_output.png.
