from data_toolkit import (
    read_csv, drop_missing, fill_missing,
    mean, median, variance, plot_histogram,
    plot_bar_chart, show_full_table
)

def main():
    data = []
    file_path = "pakistan_inflation.csv"

    while True:
        print("\n=== 🇵🇰 Pakistan Inflation Toolkit ===")
        print("1. Load CSV File")
        print("2. Show Full Data")
        print("3. Clean Missing Data")
        print("4. Analyze Inflation Rate (Mean, Median, Variance)")
        print("5. Show Histogram")
        print("6. Show Bar Chart")
        print("0. Exit")
        print("-" * 55)

        choice = input("👉 Enter your choice: ").strip()

        # --- 1. Load CSV File ---
        if choice == '1':
            custom_path = input("Enter CSV file path (or press Enter for default): ").strip()
            if not custom_path:
                custom_path = file_path
            data = read_csv(custom_path)
            if data:
                print(f"✅ Loaded {len(data)} records from '{custom_path}'.")
            else:
                print("❌ Failed to load CSV file!")

        # --- 2. Show Full Data ---
        elif choice == '2':
            show_full_table(data)

        # --- 3. Clean Missing Data ---
        elif choice == '3':
            if not data:
                print("⚠️ Please load data first.")
                continue

            print("\n🧹 Clean Missing Data Options:")
            print("1. Drop rows with missing values")
            print("2. Fill missing data with custom value")
            print("-" * 45)
            sub_choice = input("Select (1 or 2): ").strip()

            if sub_choice == '1':
                data = drop_missing(data)
                print("✅ Rows with missing data have been removed.")
            elif sub_choice == '2':
                fill_val = input("Enter value to fill missing cells: ").strip()
                data = fill_missing(data, fill_value=fill_val)
                print(f"✅ Missing values replaced with '{fill_val}'.")
            else:
                print("❌ Invalid selection in cleaning menu!")

        # --- 4. Analyze Inflation Rate ---
        elif choice == '4':
            if not data:
                print("⚠️ Please load data first.")
                continue
            try:
                rates = [float(row['Inflation']) for row in data if row['Inflation'].strip() != ""]
                print(f"📊 Mean Inflation: {mean(rates):.2f}%")
                print(f"📈 Median Inflation: {median(rates):.2f}%")
                print(f"📉 Variance: {variance(rates):.4f}")
            except KeyError:
                print("⚠️ 'Inflation' column not found in dataset.")
            except ValueError:
                print("⚠️ Inflation data contains non-numeric values.")

        # --- 5. Show Histogram ---
        elif choice == '5':
            if not data:
                print("⚠️ Please load data first.")
                continue
            rates = [row['Inflation'] for row in data if row['Inflation'].strip() != ""]
            plot_histogram(rates)

        # --- 6. Show Bar Chart ---
        elif choice == '6':
            if not data:
                print("⚠️ Please load data first.")
                continue
            years = [row['Year'] for row in data]
            rates = [row['Inflation'] for row in data]
            plot_bar_chart(years, rates)

        # --- 0. Exit ---
        elif choice == '0':
            print("👋 Exiting Toolkit. Shukriya for using Pakistan Inflation Toolkit!")
            break

        else:
            print("❌ Invalid choice! Please select between 0–6.")

if __name__ == "__main__":
    main()
