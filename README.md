# Simple Data Cleaner Project

This is my first Python project to practice data cleaning techniques. This project was created to apply fundamental Python concepts that have been learned—such as functions, loops, and conditional logic—to a real-world use case.

# Key Features

This script is designed to perform basic data cleaning tasks on a comma-separated text file:

- File Reading: Reads data line by line from a text file.

- Header Separation: Automatically separates the first line as a header from the rest of the data rows.

- Whitespace Cleaning: Removes extra whitespace from the beginning and end of each data column.

- Text Normalization: Converts specific text columns (in this case, columns at index 1 and 4) to Title Case format for consistency.

- Handles Empty Values: Converts empty string values to None for better data handling.

# Tech Stack

Python 3

# How to Use

1. Save this script as data_cleaner.py.

2. Prepare your raw data file (e.g., raw_data.txt) containing comma-separated values.

3. mport the functions from this script into your main Python script.

4. Use the read_data_from_file() function to read your data, then pass the result to the clean_data() function to get the cleaned data.

# Example

import data_cleaner

# 1. Read raw data from the file

raw_lines = data_cleaner.read_data_from_file('raw_data.txt')

# 2. Clean the data

if raw_lines:
header, cleaned_data = data_cleaner.clean_data(raw_lines)
print("Header:", header)
print("Cleaned Data:", cleaned_data)
