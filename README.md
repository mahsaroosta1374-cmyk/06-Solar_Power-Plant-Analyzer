# Solar Power Plant Analyzer

## Overview

A Python-based solar power plant monitoring and analysis system for managing daily solar energy production records.

The program uses Object-Oriented Programming to store daily information about energy generation, sunlight duration, temperature, and weather conditions. It provides functionality for adding, editing, removing, searching, and analyzing daily solar plant records.

The project also uses CSV file handling to save records and load them again between program executions.

This project was developed as part of a Python programming practice series and focuses on **Object-Oriented Programming, data validation, CSV file handling, searching, statistics, and basic solar energy data analysis**.

---

## Features

* Add daily solar power plant records
* Remove records by date
* Edit existing records
* Search for a record by date
* Display all records
* Calculate basic production statistics
* Find the best production day
* Display sunny days
* Find days with energy production above the average
* Validate energy generation values
* Validate sunlight hours
* Validate temperature values
* Prevent duplicate records for the same date
* Save records to a CSV file
* Load existing records from a CSV file

---

## Daily Record Data

Each solar record contains the following information:

| Field            | Description                         | Unit  |
| ---------------- | ----------------------------------- | ----- |
| Date             | Date of the recorded data           | -     |
| Energy Generated | Energy generated during the day     | kWh   |
| Sunlight Hours   | Duration of sunlight during the day | hours |
| Temperature      | Recorded temperature                | °C    |
| Weather          | Weather condition                   | -     |

---

## Main Analysis Functions

### Statistics

The `statistics()` method calculates several basic performance indicators from the available records:

* Total number of recorded days
* Average energy generation
* Highest energy generation
* Lowest energy generation
* Average temperature
* Average sunlight hours

Example output:

```text
Total Days: 10
Average Energy: 245.50 kW
Highest Energy: 380.00 kW
Lowest Energy: 120.00 kW
Average Temperature: 24.5 C
Average Sunlight Hours: 7.8 h
```

### Best Production Day

The `best_production_day()` method identifies the day with the highest recorded energy generation.

It reports:

* Date
* Energy generated on that day

### Sunny Days

The `sunny_days_only()` method searches through all records and displays the dates where the weather condition is recorded as `"sunny"`.

It also counts the total number of sunny days.

### Days Above Average

The `days_above_average()` method calculates the average energy generation and then identifies all days whose energy production is greater than that average.

This provides a simple way to identify higher-than-average production days.

---

## Data Validation

The program performs basic validation when adding or editing records.

### Energy Generation

Energy generation cannot be negative.

```python
if record.energy_generated < 0:
```

### Sunlight Hours

Sunlight hours must be between 0 and 24 hours.

```python
if record.sunlight_hours < 0 or record.sunlight_hours > 24:
```

### Temperature

Temperature must be within the defined range of -40°C to 70°C.

```python
if record.temperature < -40 or record.temperature > 70:
```

### Duplicate Dates

Only one record can be stored for each date.

If a record with the same date already exists, the program prevents adding another record for that date.

---

## Project Structure

```text
Solar-Power-Plant-Analyzer/
│
├── my_package/
│   ├── __init__.py
│   └── solar_power_plant_analyzer.py
│
├── main.py
├── solar power plant analyzer.csv
└── README.md
```

---

## CSV File Handling

The project uses Python's built-in `csv` module to store and retrieve solar plant records.

### Saving Data

The `save_record()` method writes all records to:

```text
solar power plant analyzer.csv
```

The data is stored using `csv.DictWriter`.

### Loading Data

The `load_record()` method reads existing records using `csv.DictReader`.

Numeric values are converted back to `float` when the records are loaded.

The program also handles a missing CSV file using `FileNotFoundError`.

---

## Concepts Practiced

### Object-Oriented Programming

The project contains two main classes.

#### `SolarRecord`

Represents one daily solar power plant record.

It stores:

* Date
* Energy generated
* Sunlight hours
* Temperature
* Weather

The `__str__()` method provides a readable representation of each record.

#### `SolarPlant`

Manages the collection of solar records and provides methods for data management and analysis.

---

### Lists

A list is used to store all solar records:

```python
self.records = []
```

The list is used for:

* Adding records
* Removing records
* Searching records
* Editing records
* Calculating statistics
* Filtering records

---

### Loops

`for` loops are used throughout the project to:

* Search for records
* Detect duplicate dates
* Calculate totals
* Find minimum and maximum production
* Identify sunny days
* Find days above average production
* Save records to CSV

---

### Dictionaries

Dictionaries are used when converting solar records into CSV rows.

For example:

```python
record_dict = {
    "Date": existing_record.date,
    "Energy_generated": existing_record.energy_generated,
    "Sunlight_hours": existing_record.sunlight_hours,
    "Temperature": existing_record.temperature,
    "Weather": existing_record.weather
}
```

---

### Conditional Statements

Conditional statements are used for:

* Data validation
* Duplicate detection
* Searching
* Filtering
* Finding minimum and maximum values
* Identifying sunny days
* Comparing production against the average

---

### Exception Handling

The project uses `try/except` when loading the CSV file:

```python
except FileNotFoundError:
    pass
```

This prevents the program from crashing when the CSV file does not exist.

---

## Data Flow

The general workflow of the program is:

```text
Daily Solar Data
       ↓
Create SolarRecord
       ↓
Validate Record
       ↓
Add to SolarPlant
       ↓
Save to CSV
       ↓
Load Existing Records
       ↓
Search / Edit / Remove
       ↓
Calculate Statistics
       ↓
Analyze Production Performance
```

---

## Example Questions the Analyzer Can Answer

The program can answer questions such as:

* How many days have been recorded?
* What is the average daily energy generation?
* What was the highest energy production?
* What was the lowest energy production?
* Which day had the highest production?
* What was the average temperature?
* What was the average number of sunlight hours?
* Which days had sunny weather?
* How many sunny days were recorded?
* Which days generated more energy than the average?

---

## Learning Outcomes

Through this project, I practiced building a small engineering-oriented data analysis system using Python.

The project provided practical experience with:

* Object-Oriented Programming
* Managing collections of objects
* Data validation
* Searching and filtering
* Basic statistical calculations
* Minimum and maximum value detection
* CSV file storage
* CSV data loading
* Exception handling

The project also introduced the idea of using programming to analyze **solar energy performance data**, which connects Python programming with renewable energy engineering applications.

---

## Future Improvements

Possible future improvements include:

* Using `datetime` for proper date validation
* Adding sorting functions
* Adding monthly and yearly statistics
* Comparing production under different weather conditions
* Analyzing the relationship between sunlight hours and energy generation
* Calculating production efficiency
* Adding graphical data visualization
* Generating automated performance reports
* Adding more detailed weather categories
* Improving the user interface
* Adding more advanced statistical analysis

---

## How to Run

Make sure Python is installed on your system.

Run the main program:

```bash
python main.py
```

The program can then be used to manage and analyze daily solar power plant records.

---

## Author

**Mahsa Rousta**