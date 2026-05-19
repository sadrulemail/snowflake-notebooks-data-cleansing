# python XLSX_TO_CSV_CONVERTER.py
import os
import pandas as pd

# 🔹 Set your folder path
input_folder = r"C:\Users\HP\Downloads\Torgersons\excel files"   # change this
output_folder = os.path.join(input_folder, "csv")

# 🔹 Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

# 🔹 Function to clean sheet names (avoid invalid filename chars)
def clean_name(name):
    return "".join(c if c.isalnum() or c in (" ", "_", "-") else "_" for c in str(name)).strip()

# 🔹 Loop through all Excel files
for file in os.listdir(input_folder):
    if file.endswith(".xlsx"):
        file_path = os.path.join(input_folder, file)
        base_name = os.path.splitext(file)[0]

        try:
            # Read all sheets
            sheets = pd.read_excel(file_path, sheet_name=None)

            for sheet_name, df in sheets.items():
                clean_sheet = clean_name(sheet_name)

                # 👉 Final CSV name: ExcelName_SheetName.csv
                csv_filename = f"{base_name}_{clean_sheet}.csv"
                csv_path = os.path.join(output_folder, csv_filename)

                df.to_csv(csv_path, index=False, encoding='utf-8')

                print(f"✅ {file} [{sheet_name}] → {csv_filename}")

        except Exception as e:
            print(f"❌ Error processing {file}: {e}")

print("🎯 All files and sheets converted successfully!")