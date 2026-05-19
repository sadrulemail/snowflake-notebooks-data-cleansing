# python Make_small_CSV.py

import os
import pandas as pd

# 🔹 Set your folder path
input_folder = r"C:\Users\HP\Downloads\Torgersons\excel files\csv"   # change this
output_folder = os.path.join(input_folder, "Sample_data")

# 🔹 Create output folder
os.makedirs(output_folder, exist_ok=True)

# 🔹 Loop through all CSV files
for file in os.listdir(input_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(input_folder, file)
        output_path = os.path.join(output_folder, f"{file}")

        try:
            # Read only first 10 rows (very efficient for large files)
            df = pd.read_csv(file_path, nrows=10)

            # Save sample file
            df.to_csv(output_path, index=False, encoding='utf-8')

            print(f"✅ Sample created: {file} → sample_{file}")

        except Exception as e:
            print(f"❌ Error processing {file}: {e}")

print("🎯 All sample files created!")