# 🇵🇰 Pakistan Inflation Data Analysis Toolkit (2015–2025)

### 📊 Overview
This Python-based **Data Analysis Toolkit** analyzes Pakistan's inflation rates from **2015 to 2025** — without using the pandas library.  
It uses simple Python logic and `matplotlib` for visualization, making it lightweight and beginner-friendly.

---

### 🗂️ Project Structure
Pakistan_Inflation_Toolkit/
│
├── main.py # Main interactive program
├── data_toolkit.py # Helper functions for cleaning, analysis, and visualization
├── pakistan_inflation.csv # Dataset (2015–2025)
└── README.md # Project documentation file


---

### ⚙️ Features
✅ Option to load a CSV file (default: pakistan_inflation.csv)  
✅ Two separate options for handling missing data (Drop or Fill)  
✅ Statistical analysis — Mean, Median, and Variance  
✅ Visualizations: Histogram and Bar Chart  
✅ Pure Python implementation (no pandas required)  
✅ Interactive command-line interface  

---

### 🧠 Function Overview

| Function | Description |
|-----------|-------------|
| `read_csv(file_path)` | Reads a CSV file and returns data as a list of dictionaries |
| `drop_missing(data)` | Removes rows that contain missing or empty values |
| `fill_missing(data, fill_value)` | Fills missing cells with a user-defined value |
| `mean(values)` | Calculates the average (mean) of given values |
| `median(values)` | Returns the middle value from a sorted list |
| `variance(values)` | Calculates the variance of numerical data |
| `plot_histogram(values)` | Displays a histogram for numeric values |
| `plot_bar_chart(years, values)` | Displays a bar chart (Year vs Inflation) |
| `show_full_table(data)` | Prints the complete dataset in a readable tabular format |

---

### ▶️ How to Run

1. **Install Python 3** and the `matplotlib` library:
   ```bash
   pip install matplotlib
