# python CSV_files_Row_count.py
import os
import glob
import csv
from datetime import datetime

# Directory containing the CSV files
# Update this path to match where your CSV files are located
csv_directory = r"C:\Users\HP\Downloads\Torgersons\csv"  # <-- Change this

# Output CSV file path
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = os.path.join(csv_directory, f"row_count_summary_{timestamp}.csv")

# Find all CSV files in the directory
csv_files = glob.glob(os.path.join(csv_directory, "*.csv"))

# Exclude the output file itself (in case it already exists)
csv_files = [f for f in csv_files if "row_count_summary" not in os.path.basename(f)]

if not csv_files:
    print("No CSV files found in the specified directory.")
else:
    results = []

    print(f"{'File Name':<80} {'Row Count':>10}")
    print("-" * 92)

    total_rows = 0
    for filepath in sorted(csv_files):
        filename = os.path.basename(filepath)
        try:
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                row_count = sum(1 for _ in f) - 1  # Subtract 1 for header
            total_rows += row_count
            results.append({"File Name": filename, "Row Count": row_count, "Status": "OK"})
            print(f"{filename:<80} {row_count:>10,}")
        except Exception as e:
            results.append({"File Name": filename, "Row Count": 0, "Status": f"ERROR: {e}"})
            print(f"{filename:<80} ERROR: {e}")

    print("-" * 92)
    print(f"{'TOTAL':<80} {total_rows:>10,}")

    # Append total row to results
    results.append({"File Name": "TOTAL", "Row Count": total_rows, "Status": ""})

    # Write output CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as out_f:
        fieldnames = ["File Name", "Row Count", "Status"]
        writer = csv.DictWriter(out_f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✅ Summary saved to: {output_file}")