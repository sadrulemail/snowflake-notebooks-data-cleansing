import os
import re

folder_path = r"C:\Users\HP\Downloads\Torgersons\excel files\csv"  # Change this to your folder path
column_names_folder = os.path.join(folder_path, "COLUMN_NAMES")

# Create COLUMN_NAMES folder if it doesn't exist
os.makedirs(column_names_folder, exist_ok=True)

for filename in os.listdir(folder_path):
    # Skip folders
    if os.path.isdir(os.path.join(folder_path, filename)):
        continue

    new_filename = re.sub(r' +', '_', filename)       # Replace spaces with _
    new_filename = re.sub(r'_-_', '_', new_filename)  # Replace _-_ with _

    # Check if file ends with COLUMN_NAMES (before extension)
    name_without_ext = os.path.splitext(new_filename)[0]
    if name_without_ext.endswith("COLUMN_NAMES"):
        dest_folder = column_names_folder
    else:
        dest_folder = folder_path

    old_path = os.path.join(folder_path, filename)
    new_path = os.path.join(dest_folder, new_filename)

    os.rename(old_path, new_path)
    if filename != new_filename or dest_folder == column_names_folder:
        print(f"Renamed & Moved: {filename}\n             →  {new_path}\n")

print("Done!")