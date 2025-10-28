import csv
import matplotlib.pyplot as plt

# --- Read CSV File ---
def read_csv(file_path):
    data = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        return data
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        return []
    except Exception as e:
        print(f"⚠️ Error reading CSV: {e}")
        return []


# --- Drop Missing Data (rows with empty fields) ---
def drop_missing(data):
    if not data:
        print("⚠️ No data available.")
        return data

    cleaned_data = [row for row in data if all(val.strip() != "" for val in row.values())]
    print(f"🧹 Removed {len(data) - len(cleaned_data)} rows with missing values.")
    return cleaned_data


# --- Fill Missing Data (replace empty cells with a given value) ---
def fill_missing(data, fill_value="N/A"):
    if not data:
        print("⚠️ No data available.")
        return data

    for row in data:
        for key, val in row.items():
            if val.strip() == "":
                row[key] = fill_value
    print("🩹 Missing values filled successfully.")
    return data


# --- Display Full Table ---
def show_full_table(data):
    if not data:
        print("⚠️ No data to display.")
        return

    headers = data[0].keys()
    print("\n📋 Full Data Table:")
    print("-" * 60)
    print("\t".join(headers))
    print("-" * 60)

    for row in data:
        print("\t".join(row.values()))
    print("-" * 60)
    print(f"Total Rows: {len(data)}")


# --- Statistical Calculations ---
def mean(values):
    return sum(values) / len(values) if values else 0

def median(values):
    if not values:
        return 0
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    return (sorted_vals[mid] if n % 2 else (sorted_vals[mid - 1] + sorted_vals[mid]) / 2)

def variance(values):
    if not values:
        return 0
    avg = mean(values)
    return sum((x - avg) ** 2 for x in values) / len(values)


# --- Plot Histogram ---
def plot_histogram(values):
    try:
        values = list(map(float, values))
        plt.hist(values, bins=10)
        plt.title("Pakistan Inflation Rate Histogram")
        plt.xlabel("Inflation (%)")
        plt.ylabel("Frequency")
        plt.show()
    except ValueError:
        print("⚠️ Non-numeric data found in inflation values!")


# --- Plot Bar Chart ---
def plot_bar_chart(years, values):
    try:
        values = list(map(float, values))
        plt.bar(years, values)
        plt.title("Pakistan Inflation Rate by Year")
        plt.xlabel("Year")
        plt.ylabel("Inflation (%)")
        plt.xticks(rotation=45)
        plt.show()
    except ValueError:
        print("⚠️ Non-numeric inflation data found!")
